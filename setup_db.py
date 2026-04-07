from app import app, db, User, Branch, Subject, Admin, Student

with app.app_context():
    # 1. Clear and Create Tables
    db.drop_all()
    db.create_all()

    # 2. Add Branches
    cse = Branch(id=1, branch_name='CSE')
    ece = Branch(id=2, branch_name='ECE')
    db.session.add_all([cse, ece])

    # 3. Add Subjects
    db.session.add_all([
        Subject(subject_code='CS401', subject_name='Database Management', semester=4),
        Subject(subject_code='CS402', subject_name='Operating Systems', semester=4),
        Subject(subject_code='EC401', subject_name='Digital Signal Processing', semester=4)
    ])

    # 4. Add Admins (5 records)
    admin_data = [
        ('admin1', 'Sravan', 'Computer Science'),
        ('admin2', 'Shiva', 'Electronics'),
        ('admin3', 'Anusha', 'Mathematics'),
        ('admin4', 'Shayam', 'Information Technology'),
        ('admin5', 'Lina', 'Physics')
    ]
    for username, name, dept in admin_data:
        u = User(username=username, password='pass123', role='admin')
        db.session.add(u)
        db.session.flush()
        db.session.add(Admin(user_id=u.id, staff_name=name, department=dept))

    # 5. Add Students (All Sections A, B, C for both Branches)
    
    # Helper to bulk add students
    def add_students(student_list, branch_id, section):
        for username, roll, name in student_list:
            u = User(username=username, password='std123', role='student')
            db.session.add(u)
            db.session.flush()
            db.session.add(Student(
                user_id=u.id, roll_no=roll, full_name=name, 
                branch_id=branch_id, semester=4, section=section
            ))

    # CSE Students
    add_students([
        ('csea1', 'CSE-A-101', 'Alina'), ('csea2', 'CSE-A-102', 'Bella'), ('csea3', 'CSE-A-103', 'Kiyara'), ('csea4', 'CSE-A-104', 'Daisy'), ('csea5', 'CSE-A-105', 'Robin')
    ], 1, 'A')
    add_students([
        ('cseb1', 'CSE-B-201', 'Flora'), ('cseb2', 'CSE-B-202', 'George'), ('cseb3', 'CSE-B-203', 'Hari'), ('cseb4', 'CSE-B-204', 'Ian'), ('cseb5', 'CSE-B-205', 'Julia')
    ], 1, 'B')
    add_students([
        ('csec1', 'CSE-C-301', 'Kevin'), ('csec2', 'CSE-C-302', 'Lila'), ('csec3', 'CSE-C-303', 'Mani'), ('csec4', 'CSE-C-304', 'Nora'), ('csec5', 'CSE-C-305', 'Isaac')
    ], 1, 'C')

    # ECE Students
    add_students([
        ('ecea1', 'ECE-A-101', 'Priya'), ('ecea2', 'ECE-A-102', 'Rena'), ('ecea3', 'ECE-A-103', 'Rani'), ('ecea4', 'ECE-A-104', 'Sophia'), ('ecea5', 'ECE-A-105', 'Thomas')
    ], 2, 'A')
    add_students([
        ('eceb1', 'ECE-B-201', 'Genny'), ('eceb2', 'ECE-B-202', 'Victor'), ('eceb3', 'ECE-B-203', 'Vihan'), ('eceb4', 'ECE-B-204', 'Xavier'), ('eceb5', 'ECE-B-205', 'Yara')
    ], 2, 'B')
    add_students([
        ('ecec1', 'ECE-C-301', 'Zane'), ('ecec2', 'ECE-C-302', 'Amara'), ('ecec3', 'ECE-C-303', 'Benny'), ('ecec4', 'ECE-C-304', 'Kenny'), ('ecec5', 'ECE-C-305', 'Daniel')
    ], 2, 'C')

    db.session.commit()
    print("Database synced with SQL data successfully!")