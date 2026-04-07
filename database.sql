DROP DATABASE IF EXISTS attendance_system;
CREATE DATABASE attendance_system;
USE attendance_system;

-- Authentication
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role ENUM('admin', 'student') NOT NULL
);

-- Branches
CREATE TABLE branches (
    id INT AUTO_INCREMENT PRIMARY KEY,
    branch_name VARCHAR(50) UNIQUE NOT NULL
);

-- Subjects
CREATE TABLE subjects (
    id INT AUTO_INCREMENT PRIMARY KEY,
    subject_code VARCHAR(20) UNIQUE NOT NULL,
    subject_name VARCHAR(100) NOT NULL,
    semester TINYINT NOT NULL
);

-- Admin Profiles
CREATE TABLE admins (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT UNIQUE NOT NULL,
    staff_name VARCHAR(100) NOT NULL,
    department VARCHAR(50),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Student Profiles
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT UNIQUE NOT NULL,
    roll_no VARCHAR(20) UNIQUE NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    branch_id INT NOT NULL,
    semester TINYINT NOT NULL,
    section CHAR(1) NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (branch_id) REFERENCES branches(id) ON DELETE CASCADE
);

-- Attendance (Unique constraint prevents double-marking same student/subject/day)
CREATE TABLE attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    subject_id INT NOT NULL,
    admin_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    status ENUM('Present', 'Absent') NOT NULL,
    UNIQUE KEY unique_daily_entry (student_id, subject_id, attendance_date),
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (subject_id) REFERENCES subjects(id) ON DELETE CASCADE,
    FOREIGN KEY (admin_id) REFERENCES admins(id) ON DELETE CASCADE
);

INSERT INTO branches (id, branch_name) VALUES (1, 'CSE'), (2, 'ECE');

-- Inserting 5 Admins
INSERT INTO users (username, password, role) VALUES 
('admin1', 'pass123', 'admin'), ('admin2', 'pass123', 'admin'),
('admin3', 'pass123', 'admin'), ('admin4', 'pass123', 'admin'), ('admin5', 'pass123', 'admin');

INSERT INTO admins (user_id, staff_name, department) VALUES 
(1, 'Dr. Aris Thorne', 'Computer Science'),
(2, 'Prof. Sarah Jenkins', 'Electronics'),
(3, 'Dr. Marcus Vane', 'Mathematics'),
(4, 'Elena Rodriguez', 'IT'),
(5, 'James Sterling', 'Physics');

-- Updating the names for the 5 Admin accounts
UPDATE admins SET staff_name = 'Sravan', department = 'Computer Science' WHERE user_id = 1;
UPDATE admins SET staff_name = 'Shiva', department = 'Electronics' WHERE user_id = 2;
UPDATE admins SET staff_name = 'Anusha', department = 'Mathematics' WHERE user_id = 3;
UPDATE admins SET staff_name = 'Shayam', department = 'Information Technology' WHERE user_id = 4;
UPDATE admins SET staff_name = 'Lina', department = 'Physics' WHERE user_id = 5;


-- --- CSE BRANCH (Branch 1) ---
-- Section A
INSERT INTO users (username, password, role) VALUES ('csea1','std123','student'),('csea2','std123','student'),('csea3','std123','student'),('csea4','std123','student'),('csea5','std123','student');
INSERT INTO students (user_id, roll_no, full_name, branch_id, semester, section) VALUES
(6, 'CSE-A-101', 'Alina', 1, 4, 'A'), (7, 'CSE-A-102', 'Bella', 1, 4, 'A'), (8, 'CSE-A-103', 'Kiyara', 1, 4, 'A'), (9, 'CSE-A-104', 'Daisy', 1, 4, 'A'), (10, 'CSE-A-105', 'Robin', 1, 4, 'A');

-- Section B
INSERT INTO users (username, password, role) VALUES ('cseb1','std123','student'),('cseb2','std123','student'),('cseb3','std123','student'),('cseb4','std123','student'),('cseb5','std123','student');
INSERT INTO students (user_id, roll_no, full_name, branch_id, semester, section) VALUES
(11, 'CSE-B-201', 'Flora', 1, 4, 'B'), (12, 'CSE-B-202', 'George', 1, 4, 'B'), (13, 'CSE-B-203', 'Hari', 1, 4, 'B'), (14, 'CSE-B-204', 'Ian', 1, 4, 'B'), (15, 'CSE-B-205', 'Julia', 1, 4, 'B');

-- Section C
INSERT INTO users (username, password, role) VALUES ('csec1','std123','student'),('csec2','std123','student'),('csec3','std123','student'),('csec4','std123','student'),('csec5','std123','student');
INSERT INTO students (user_id, roll_no, full_name, branch_id, semester, section) VALUES
(16, 'CSE-C-301', 'Kevin', 1, 4, 'C'), (17, 'CSE-C-302', 'Lila', 1, 4, 'C'), (18, 'CSE-C-303', 'Mani', 1, 4, 'C'), (19, 'CSE-C-304', 'Nora', 1, 4, 'C'), (20, 'CSE-C-305', 'Isaac', 1, 4, 'C');

-- --- ECE BRANCH (Branch 2) ---
-- Section A
INSERT INTO users (username, password, role) VALUES ('ecea1','std123','student'),('ecea2','std123','student'),('ecea3','std123','student'),('ecea4','std123','student'),('ecea5','std123','student');
INSERT INTO students (user_id, roll_no, full_name, branch_id, semester, section) VALUES
(21, 'ECE-A-101', 'Priya', 2, 4, 'A'), (22, 'ECE-A-102', 'Rena', 2, 4, 'A'), (23, 'ECE-A-103', 'Rani', 2, 4, 'A'), (24, 'ECE-A-104', 'Sophia', 2, 4, 'A'), (25, 'ECE-A-105', 'Thomas', 2, 4, 'A');

-- Section B
INSERT INTO users (username, password, role) VALUES ('eceb1','std123','student'),('eceb2','std123','student'),('eceb3','std123','student'),('eceb4','std123','student'),('eceb5','std123','student');
INSERT INTO students (user_id, roll_no, full_name, branch_id, semester, section) VALUES
(26, 'ECE-B-201', 'Genny', 2, 4, 'B'), (27, 'ECE-B-202', 'Victor', 2, 4, 'B'), (28, 'ECE-B-203', 'Vihan', 2, 4, 'B'), (29, 'ECE-B-204', 'Xavier', 2, 4, 'B'), (30, 'ECE-B-205', 'Yara', 2, 4, 'B');

-- Section C
INSERT INTO users (username, password, role) VALUES ('ecec1','std123','student'),('ecec2','std123','student'),('ecec3','std123','student'),('ecec4','std123','student'),('ecec5','std123','student');
INSERT INTO students (user_id, roll_no, full_name, branch_id, semester, section) VALUES
(31, 'ECE-C-301', 'Zane', 2, 4, 'C'), (32, 'ECE-C-302', 'Amara', 2, 4, 'C'), (33, 'ECE-C-303', 'Benny', 2, 4, 'C'), (34, 'ECE-C-304', 'Kenny', 2, 4, 'C'), (35, 'ECE-C-305', 'Daniel', 2, 4, 'C');

INSERT INTO subjects (subject_code, subject_name, semester) VALUES 
('CS401', 'Database Management', 4),
('CS402', 'Operating Systems', 4),
('EC401', 'Digital Signal Processing', 4);

ALTER TABLE students 
ADD COLUMN class_name VARCHAR(50) DEFAULT 'B.Tech' AFTER semester;

ALTER TABLE attendance 
ADD COLUMN class_name VARCHAR(50) AFTER status;

ALTER TABLE students 
ADD COLUMN section CHAR(1) NOT NULL DEFAULT 'A';

ALTER TABLE attendance 
ADD COLUMN section CHAR(1) NOT NULL DEFAULT 'A';

ALTER TABLE attendance 
ADD COLUMN section CHAR(1) NOT NULL DEFAULT 'A';

ALTER TABLE attendance 
ADD COLUMN class_name VARCHAR(50) DEFAULT 'B.Tech';