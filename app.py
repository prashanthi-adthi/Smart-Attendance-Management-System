from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import date
import os

app = Flask(__name__)
app.secret_key = 'ams_secret_key'

# SQLite Database Configuration
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'attendance.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- MODELS ---

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(20), nullable=False)

class Branch(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    branch_name = db.Column(db.String(50), nullable=False)
    students = db.relationship('Student', backref='branch', lazy=True)

class Subject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    subject_code = db.Column(db.String(20), unique=True) # Added
    subject_name = db.Column(db.String(100), nullable=False)
    semester = db.Column(db.Integer) # Added

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    roll_no = db.Column(db.String(20), unique=True)
    full_name = db.Column(db.String(100))
    branch_id = db.Column(db.Integer, db.ForeignKey('branch.id'))
    semester = db.Column(db.Integer) # Added
    section = db.Column(db.String(5))
    
class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    staff_name = db.Column(db.String(100))
    department = db.Column(db.String(50))

class Attendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'))
    subject_id = db.Column(db.Integer, db.ForeignKey('subject.id'))
    admin_id = db.Column(db.Integer, db.ForeignKey('admin.id'))
    attendance_date = db.Column(db.String(20))
    status = db.Column(db.String(10))
    section = db.Column(db.String(5))
    __table_args__ = (db.UniqueConstraint('student_id', 'subject_id', 'attendance_date', name='_student_subject_date_uc'),)

# --- ROUTES ---

@app.route('/')
def index():
    return render_template('home.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        role = request.form.get('role')
        
        user = User.query.filter_by(username=username, password=password, role=role).first()
        
        if user:
            session['user_id'] = user.id
            session['role'] = user.role
            
            if role == 'admin':
                adm = Admin.query.filter_by(user_id=user.id).first()
                if adm:
                    session['profile_id'] = adm.id
                    session['name'] = adm.staff_name
                    session['dept'] = adm.department
            else:
                std = Student.query.filter_by(user_id=user.id).first()
                if std:
                    session['profile_id'] = std.id
                    session['name'] = std.full_name
                    session['roll_no'] = std.roll_no
            
            return redirect(url_for('dashboard'))
        
        flash("Login Failed: Invalid credentials or role", "danger")
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session: 
        return redirect(url_for('login'))
    
    if session['role'] == 'admin':
        branches = Branch.query.all()
        
        branch_filter = request.args.get('branch_id', type=int)
        if not branch_filter and branches:
            branch_filter = branches[0].id
        
        section_filter = request.args.get('section', 'A')
        
        # Only fetch students for the selected Branch and Section
        stds = Student.query.filter_by(branch_id=branch_filter, section=section_filter).all()
        subs = Subject.query.all()
        total_courses = Subject.query.count()

        attendance_stats = []
        for s in stds:
            total_days = Attendance.query.filter_by(student_id=s.id).count()
            present_days = Attendance.query.filter_by(student_id=s.id, status='Present').count()
            pct = int((present_days / total_days * 100)) if total_days > 0 else 0
            attendance_stats.append((s.full_name, pct))

        return render_template('admin.html', 
                               students=stds, 
                               subjects=subs, 
                               branches=branches,
                               stats={'courses': total_courses},
                               attendance_stats=attendance_stats,
                               current_branch=branch_filter,
                               current_section=section_filter,
                               current_date_raw=date.today())
    
    else:
        reports = db.session.query(Attendance.attendance_date, Subject.subject_name, Attendance.status)\
            .join(Subject, Attendance.subject_id == Subject.id)\
            .filter(Attendance.student_id == session['profile_id'])\
            .order_by(Attendance.attendance_date.desc()).all()

        total = len(reports)
        attended = sum(1 for r in reports if r.status == 'Present')
        stats = {
            'total': total,
            'attended': attended,
            'absent': total - attended,
            'percent': int(round((attended / total * 100), 0)) if total > 0 else 0
        }
        stats['absent_percent'] = 100 - stats['percent'] if total > 0 else 0

        return render_template('student.html', reports=reports, stats=stats)

@app.route('/mark_attendance', methods=['POST'])
def mark_attendance():
    if 'profile_id' not in session: return redirect(url_for('login'))
    
    att_date = request.form.get('attendance_date')
    sub_id = request.form.get('subject_id')
    present_list = request.form.getlist('present_students') # List of student IDs checked 'Present'
    
    # CRITICAL CHANGE: We need to know which section/branch we are marking for
    # to avoid marking every other student in the database as 'Absent'
    branch_id = request.form.get('branch_id')
    section = request.form.get('section')
    
    # We fetch only students from this specific section to process
    target_students = Student.query.filter_by(branch_id=branch_id, section=section).all()
    
    for s in target_students:
        status = 'Present' if str(s.id) in present_list else 'Absent'
        
        # Check if record exists for update, otherwise create new
        existing = Attendance.query.filter_by(student_id=s.id, subject_id=sub_id, attendance_date=att_date).first()
        if existing:
            existing.status = status
        else:
            new_att = Attendance(
                student_id=s.id, 
                subject_id=sub_id, 
                admin_id=session['profile_id'], 
                attendance_date=att_date, 
                status=status, 
                section=s.section
            )
            db.session.add(new_att)
            
    db.session.commit()
    flash(f"Attendance for Section {section} processed successfully!", "success")
    return redirect(url_for('dashboard', branch_id=branch_id, section=section))

@app.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        username = request.form.get('username')
        new_password = request.form.get('new_password')
        
        user = User.query.filter_by(username=username).first()
        if user:
            user.password = new_password
            db.session.commit()
            flash("Password reset successful! Please login.", "success")
            return redirect(url_for('login'))
        else:
            flash("Username not found.", "danger")
            
    return render_template('forgot_password.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all() 
    app.run(debug=True)