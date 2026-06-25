import sqlite3

conn = sqlite3.connect("college.db")

cursor = conn.cursor()

# DEPARTMENTS TABLE

cursor.execute('''
CREATE TABLE IF NOT EXISTS departments(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dept_code TEXT UNIQUE,
    dept_name TEXT,
    hod_name TEXT,
    hod_id TEXT UNIQUE
)
''')

# INSERT DEPARTMENTS DATA

try:
    cursor.execute('''
    INSERT INTO departments(dept_code, dept_name, hod_name, hod_id)
    VALUES (?, ?, ?, ?)
    ''', ('CSE', 'Computer Science Engineering', 'Dr. Ramesh Kumar', 'HOD_CSE'))
    
    cursor.execute('''
    INSERT INTO departments(dept_code, dept_name, hod_name, hod_id)
    VALUES (?, ?, ?, ?)
    ''', ('IT', 'Information Technology', 'Dr. Priya Sharma', 'HOD_IT'))
    
    cursor.execute('''
    INSERT INTO departments(dept_code, dept_name, hod_name, hod_id)
    VALUES (?, ?, ?, ?)
    ''', ('EEE', 'Electrical and Electronics Engineering', 'Dr. Ajay Verma', 'HOD_EEE'))
    
    cursor.execute('''
    INSERT INTO departments(dept_code, dept_name, hod_name, hod_id)
    VALUES (?, ?, ?, ?)
    ''', ('ECE', 'Electronics and Communication Engineering', 'Dr. Vikram Singh', 'HOD_ECE'))
    
    cursor.execute('''
    INSERT INTO departments(dept_code, dept_name, hod_name, hod_id)
    VALUES (?, ?, ?, ?)
    ''', ('MECH', 'Mechanical Engineering', 'Dr. Suresh Kumar', 'HOD_MECH'))
    
    cursor.execute('''
    INSERT INTO departments(dept_code, dept_name, hod_name, hod_id)
    VALUES (?, ?, ?, ?)
    ''', ('EI', 'Electronics & Instrumentation', 'Dr. Kavya Singh', 'HOD_EI'))
    
    cursor.execute('''
    INSERT INTO departments(dept_code, dept_name, hod_name, hod_id)
    VALUES (?, ?, ?, ?)
    ''', ('CYBER', 'Cyber Security', 'Dr. Neha Gupta', 'HOD_CYBER'))
    
    cursor.execute('''
    INSERT INTO departments(dept_code, dept_name, hod_name, hod_id)
    VALUES (?, ?, ?, ?)
    ''', ('AUTO', 'Automobile Engineering', 'Dr. Rajesh Patel', 'HOD_AUTO'))
except:
    pass

# STUDENT TABLE

cursor.execute('''
CREATE TABLE IF NOT EXISTS student_login(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT,
    roll_number TEXT UNIQUE,
    department TEXT,
    dept_code TEXT,
    class_year TEXT,
    section TEXT,
    email TEXT,
    password TEXT,
    FOREIGN KEY(dept_code) REFERENCES departments(dept_code)
)
''')

# INSERT SAMPLE STUDENT DATA

try:
    # CSE Department
    cursor.execute('''
    INSERT INTO student_login(student_name, roll_number, department, dept_code, class_year, section, email, password)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', ('John Doe', 'CSE001', 'Computer Science Engineering', 'CSE', '2nd Year', 'A', 'john@college.com', 'pass123'))
    
    cursor.execute('''
    INSERT INTO student_login(student_name, roll_number, department, dept_code, class_year, section, email, password)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', ('Jane Smith', 'CSE002', 'Computer Science Engineering', 'CSE', '2nd Year', 'B', 'jane@college.com', 'pass123'))
    
    # IT Department
    cursor.execute('''
    INSERT INTO student_login(student_name, roll_number, department, dept_code, class_year, section, email, password)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', ('Ravi Kumar', 'IT001', 'Information Technology', 'IT', '2nd Year', 'A', 'ravi@college.com', 'pass123'))
    
    # ECE Department
    cursor.execute('''
    INSERT INTO student_login(student_name, roll_number, department, dept_code, class_year, section, email, password)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', ('Anita Singh', 'ECE001', 'Electronics and Communication Engineering', 'ECE', '2nd Year', 'A', 'anita@college.com', 'pass123'))
    
    # EEE Department
    cursor.execute('''
    INSERT INTO student_login(student_name, roll_number, department, dept_code, class_year, section, email, password)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', ('Rohan Verma', 'EEE001', 'Electrical and Electronics Engineering', 'EEE', '2nd Year', 'A', 'rohan@college.com', 'pass123'))
    
    # MECH Department
    cursor.execute('''
    INSERT INTO student_login(student_name, roll_number, department, dept_code, class_year, section, email, password)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', ('Priya Nair', 'MECH001', 'Mechanical Engineering', 'MECH', '2nd Year', 'A', 'priya@college.com', 'pass123'))
    
    # EI Department
    cursor.execute('''
    INSERT INTO student_login(student_name, roll_number, department, dept_code, class_year, section, email, password)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', ('Arjun Reddy', 'EI001', 'Electronics & Instrumentation', 'EI', '2nd Year', 'A', 'arjun@college.com', 'pass123'))
    
    # CYBER Department
    cursor.execute('''
    INSERT INTO student_login(student_name, roll_number, department, dept_code, class_year, section, email, password)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', ('Sophia Khan', 'CYBER001', 'Cyber Security', 'CYBER', '2nd Year', 'A', 'sophia@college.com', 'pass123'))
    
    # AUTO Department
    cursor.execute('''
    INSERT INTO student_login(student_name, roll_number, department, dept_code, class_year, section, email, password)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', ('Aditya Mishra', 'AUTO001', 'Automobile Engineering', 'AUTO', '2nd Year', 'A', 'aditya@college.com', 'pass123'))
    
    # Test User
    cursor.execute('''
    INSERT INTO student_login(student_name, roll_number, department, dept_code, class_year, section, email, password)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', ('crispin', '08', 'Computer Science Engineering', 'CSE', '2nd Year', 'A', 'crispin@college.com', 'pass123'))
except:
    pass

# FACULTY TABLE

cursor.execute('''
CREATE TABLE IF NOT EXISTS faculty_login(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    faculty_name TEXT,
    faculty_id TEXT UNIQUE,
    department TEXT,
    dept_code TEXT,
    class_handling TEXT,
    section TEXT,
    password TEXT,
    FOREIGN KEY(dept_code) REFERENCES departments(dept_code)
)
''')

# INSERT SAMPLE FACULTY DATA

try:
    # CSE Department - Sections A, B, C, D
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Sharma', 'FAC_CSE_A', 'Computer Science Engineering', 'CSE', '2nd Year', 'A', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Patel', 'FAC_CSE_B', 'Computer Science Engineering', 'CSE', '2nd Year', 'B', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Gupta', 'FAC_CSE_C', 'Computer Science Engineering', 'CSE', '2nd Year', 'C', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Desai', 'FAC_CSE_D', 'Computer Science Engineering', 'CSE', '2nd Year', 'D', 'fac123'))
    
    # IT Department - Sections A, B, C, D
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Kumar', 'FAC_IT_A', 'Information Technology', 'IT', '2nd Year', 'A', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Singh', 'FAC_IT_B', 'Information Technology', 'IT', '2nd Year', 'B', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Verma', 'FAC_IT_C', 'Information Technology', 'IT', '2nd Year', 'C', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Nair', 'FAC_IT_D', 'Information Technology', 'IT', '2nd Year', 'D', 'fac123'))
    
    # EEE Department - Sections A, B, C, D
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Raj', 'FAC_EEE_A', 'Electrical and Electronics Engineering', 'EEE', '2nd Year', 'A', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Jain', 'FAC_EEE_B', 'Electrical and Electronics Engineering', 'EEE', '2nd Year', 'B', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Malhotra', 'FAC_EEE_C', 'Electrical and Electronics Engineering', 'EEE', '2nd Year', 'C', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Reddy', 'FAC_EEE_D', 'Electrical and Electronics Engineering', 'EEE', '2nd Year', 'D', 'fac123'))
    
    # ECE Department - Sections A, B, C, D
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Khan', 'FAC_ECE_A', 'Electronics and Communication Engineering', 'ECE', '2nd Year', 'A', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Kapoor', 'FAC_ECE_B', 'Electronics and Communication Engineering', 'ECE', '2nd Year', 'B', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Saxena', 'FAC_ECE_C', 'Electronics and Communication Engineering', 'ECE', '2nd Year', 'C', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Arora', 'FAC_ECE_D', 'Electronics and Communication Engineering', 'ECE', '2nd Year', 'D', 'fac123'))
    
    # MECH Department - Sections A, B, C, D
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Sinha', 'FAC_MECH_A', 'Mechanical Engineering', 'MECH', '2nd Year', 'A', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Bhat', 'FAC_MECH_B', 'Mechanical Engineering', 'MECH', '2nd Year', 'B', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Menon', 'FAC_MECH_C', 'Mechanical Engineering', 'MECH', '2nd Year', 'C', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Iyer', 'FAC_MECH_D', 'Mechanical Engineering', 'MECH', '2nd Year', 'D', 'fac123'))
    
    # EI Department - Sections A, B, C, D
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Misra', 'FAC_EI_A', 'Electronics & Instrumentation', 'EI', '2nd Year', 'A', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Nambiar', 'FAC_EI_B', 'Electronics & Instrumentation', 'EI', '2nd Year', 'B', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Chopra', 'FAC_EI_C', 'Electronics & Instrumentation', 'EI', '2nd Year', 'C', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Dutta', 'FAC_EI_D', 'Electronics & Instrumentation', 'EI', '2nd Year', 'D', 'fac123'))
    
    # CYBER Department - Sections A, B, C, D
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Roy', 'FAC_CYBER_A', 'Cyber Security', 'CYBER', '2nd Year', 'A', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Sharma', 'FAC_CYBER_B', 'Cyber Security', 'CYBER', '2nd Year', 'B', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Pillai', 'FAC_CYBER_C', 'Cyber Security', 'CYBER', '2nd Year', 'C', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Ghosh', 'FAC_CYBER_D', 'Cyber Security', 'CYBER', '2nd Year', 'D', 'fac123'))
    
    # AUTO Department - Sections A, B, C, D
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Mehta', 'FAC_AUTO_A', 'Automobile Engineering', 'AUTO', '2nd Year', 'A', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Bose', 'FAC_AUTO_B', 'Automobile Engineering', 'AUTO', '2nd Year', 'B', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Das', 'FAC_AUTO_C', 'Automobile Engineering', 'AUTO', '2nd Year', 'C', 'fac123'))
    
    cursor.execute('''
    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Prof. Rao', 'FAC_AUTO_D', 'Automobile Engineering', 'AUTO', '2nd Year', 'D', 'fac123'))
except:
    pass

# HOD LOGIN TABLE (linked to departments)

cursor.execute('''
CREATE TABLE IF NOT EXISTS hod_login(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hod_name TEXT,
    hod_id TEXT UNIQUE,
    dept_code TEXT,
    password TEXT,
    FOREIGN KEY(dept_code) REFERENCES departments(dept_code)
)
''')

# INSERT HOD DATA

try:
    cursor.execute('''
    INSERT INTO hod_login(hod_name, hod_id, dept_code, password)
    VALUES (?, ?, ?, ?)
    ''', ('Dr. Ramesh Kumar', 'HOD_CSE', 'CSE', 'hod123'))
    
    cursor.execute('''
    INSERT INTO hod_login(hod_name, hod_id, dept_code, password)
    VALUES (?, ?, ?, ?)
    ''', ('Dr. Priya Sharma', 'HOD_IT', 'IT', 'hod123'))
    
    cursor.execute('''
    INSERT INTO hod_login(hod_name, hod_id, dept_code, password)
    VALUES (?, ?, ?, ?)
    ''', ('Dr. Ajay Verma', 'HOD_EEE', 'EEE', 'hod123'))
    
    cursor.execute('''
    INSERT INTO hod_login(hod_name, hod_id, dept_code, password)
    VALUES (?, ?, ?, ?)
    ''', ('Dr. Vikram Singh', 'HOD_ECE', 'ECE', 'hod123'))
    
    cursor.execute('''
    INSERT INTO hod_login(hod_name, hod_id, dept_code, password)
    VALUES (?, ?, ?, ?)
    ''', ('Dr. Suresh Kumar', 'HOD_MECH', 'MECH', 'hod123'))
    
    cursor.execute('''
    INSERT INTO hod_login(hod_name, hod_id, dept_code, password)
    VALUES (?, ?, ?, ?)
    ''', ('Dr. Kavya Singh', 'HOD_EI', 'EI', 'hod123'))
    
    cursor.execute('''
    INSERT INTO hod_login(hod_name, hod_id, dept_code, password)
    VALUES (?, ?, ?, ?)
    ''', ('Dr. Neha Gupta', 'HOD_CYBER', 'CYBER', 'hod123'))
    
    cursor.execute('''
    INSERT INTO hod_login(hod_name, hod_id, dept_code, password)
    VALUES (?, ?, ?, ?)
    ''', ('Dr. Rajesh Patel', 'HOD_AUTO', 'AUTO', 'hod123'))
except:
    pass

# WARDEN TABLE

cursor.execute('''
CREATE TABLE IF NOT EXISTS warden_login(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    warden_name TEXT,
    password TEXT
)
''')

try:
    cursor.execute('''
    INSERT INTO warden_login(warden_name, password)
    VALUES (?, ?)
    ''', ('Mr. Rajesh Iyer', 'rajesh123'))
    cursor.execute('''
    INSERT INTO warden_login(warden_name, password)
    VALUES (?, ?)
    ''', ('Mrs. Lakshmi Nair', 'lakshmi123'))
    cursor.execute('''
    INSERT INTO warden_login(warden_name, password)
    VALUES (?, ?)
    ''', ('Mr. Amit Patel', 'amit123'))
    cursor.execute('''
    INSERT INTO warden_login(warden_name, password)
    VALUES (?, ?)
    ''', ('Dr. Suresh Rao', 'suresh123'))
except:
    pass

# ADMIN TABLE

cursor.execute("""
CREATE TABLE IF NOT EXISTS admin_users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    admin_name TEXT,
    password TEXT
)
""")

try:
    cursor.execute("""
    INSERT INTO admin_users(admin_name, password)
    VALUES (?, ?)
    """, ('admin', 'admin123'))
except:
    pass


# CREATE LEAVE TABLE (with faculty and HOD tracking)

cursor.execute("""
CREATE TABLE IF NOT EXISTS leave_requests(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT,
    roll_number TEXT,
    department TEXT,
    dept_code TEXT,
    year_class TEXT,
    section TEXT,
    reason TEXT,
    from_date TEXT,
    to_date TEXT,
    parent_contact TEXT,
    status TEXT,
    submitted_date TEXT,
    faculty_id TEXT,
    hod_id TEXT,
    FOREIGN KEY(dept_code) REFERENCES departments(dept_code),
    FOREIGN KEY(faculty_id) REFERENCES faculty_login(faculty_id),
    FOREIGN KEY(hod_id) REFERENCES hod_login(hod_id)
)
""")

# CREATE GATEPASS TABLE (with faculty and HOD tracking)

cursor.execute("""
CREATE TABLE IF NOT EXISTS gatepass_requests(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT,
    roll_number TEXT,
    department TEXT,
    dept_code TEXT,
    year_class TEXT,
    section TEXT,
    type TEXT,
    reason TEXT,
    out_date TEXT,
    out_time TEXT,
    return_date TEXT,
    return_time TEXT,
    parent_contact TEXT,
    status TEXT,
    submitted_date TEXT,
    faculty_id TEXT,
    hod_id TEXT,
    warden_id TEXT,
    FOREIGN KEY(dept_code) REFERENCES departments(dept_code),
    FOREIGN KEY(faculty_id) REFERENCES faculty_login(faculty_id),
    FOREIGN KEY(hod_id) REFERENCES hod_login(hod_id)
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")