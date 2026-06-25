from flask import Flask, render_template, request, redirect, url_for, session, jsonify, send_file
import sqlite3
from functools import wraps
import os
from datetime import datetime
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

app = Flask(__name__)
app.secret_key = 'college_management_secret_key_2024'

DATABASE = "college.db"

# DATABASE CONNECTION

def connect_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def seed_database():
    conn = connect_db()
    cursor = conn.cursor()
    
    # Ensure warden_login table exists
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS warden_login(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        warden_name TEXT UNIQUE,
        password TEXT
    )
    ''')
    
    # Ensure admin_users table exists
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS admin_users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        admin_name TEXT UNIQUE,
        password TEXT
    )
    """)
    
    # Seed warden_login
    wardens = [
        ('Mr. Rajesh (1st Year)', 'warden123'),
        ('Mr. Suresh (2nd Year)', 'warden123'),
        ('Mr. Ramesh (3rd Year)', 'warden123'),
        ('Mr. Vikram (4th Year)', 'warden123')
    ]
    for name, pwd in wardens:
        # Check if already exists
        exist = cursor.execute("SELECT * FROM warden_login WHERE warden_name=?", (name,)).fetchone()
        if not exist:
            cursor.execute("INSERT INTO warden_login(warden_name, password) VALUES (?, ?)", (name, pwd))
            
    # Seed admin_users
    exist_admin = cursor.execute("SELECT * FROM admin_users WHERE admin_name=?", ('Admin Officer',)).fetchone()
    if not exist_admin:
        cursor.execute("INSERT INTO admin_users(admin_name, password) VALUES (?, ?)", ('Admin Officer', 'admin123'))
        
    conn.commit()
    conn.close()

seed_database()

def normalize(s):
    if not s:
        return ""
    return str(s).replace(" ", "").replace(".", "").replace("-", "").replace("/", "").lower()

def match_strings(s1, s2):
    ns1 = normalize(s1)
    ns2 = normalize(s2)
    if not ns1 or not ns2:
        return False
    return (ns1 in ns2) or (ns2 in ns1)


# LOGIN REQUIRED DECORATOR

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('home'))
        return f(*args, **kwargs)
    return decorated_function

# HOME PAGE

@app.route('/')
def home():
    session.clear()
    return render_template('index.html')

# API ENDPOINTS FOR AUTO-FILLING

@app.route('/api/get-departments')
def get_departments():
    """Get all departments"""
    conn = connect_db()
    departments = conn.execute("SELECT dept_code, dept_name FROM departments ORDER BY dept_name").fetchall()
    conn.close()
    return jsonify([dict(d) for d in departments])

@app.route('/api/get-sections/<dept_code>')
def get_sections(dept_code):
    """Get all sections for a department"""
    # Get unique sections from students in that department
    conn = connect_db()
    sections = conn.execute(
        "SELECT DISTINCT section FROM student_login WHERE dept_code=? ORDER BY section",
        (dept_code,)
    ).fetchall()
    conn.close()
    return jsonify([dict(s) for s in sections])

@app.route('/api/get-faculty/<dept_code>/<section>')
def get_faculty(dept_code, section):
    """Get faculty advisor for a specific department and section"""
    conn = connect_db()
    faculty = conn.execute(
        "SELECT faculty_name, faculty_id FROM faculty_login WHERE dept_code=? AND section=?",
        (dept_code, section)
    ).fetchone()
    conn.close()
    if faculty:
        return jsonify(dict(faculty))
    return jsonify(None)

@app.route('/api/get-hod/<dept_code>')
def get_hod(dept_code):
    """Get HOD for a specific department"""
    conn = connect_db()
    hod = conn.execute(
        "SELECT hod_name, hod_id FROM hod_login WHERE dept_code=?",
        (dept_code,)
    ).fetchone()
    conn.close()
    if hod:
        return jsonify(dict(hod))
    return jsonify(None)

# LOGIN

@app.route('/login', methods=['POST'])
def login():
    role = request.form.get('role')
    
    if role == 'Student':
        student_name = request.form.get('student_name')
        roll_number = request.form.get('roll_number')
        department = request.form.get('department')
        section = request.form.get('section')
        password = request.form.get('password')
        
        if roll_number and password:
            conn = connect_db()
            db_student = conn.execute(
                "SELECT * FROM student_login WHERE roll_number=?",
                (roll_number,)
            ).fetchone()
            
            if db_student:
                # All fields MUST match logically
                if (match_strings(db_student['student_name'], student_name) and
                    (match_strings(db_student['dept_code'], department) or match_strings(db_student['department'], department)) and
                    match_strings(db_student['section'], section) and
                    db_student['password'].strip() == password.strip()):
                    
                    session['user_id'] = db_student['roll_number']
                    session['role'] = 'Student'
                    session['name'] = db_student['student_name']
                    session['roll_number'] = db_student['roll_number']
                    session['department'] = db_student['department']
                    session['dept_code'] = db_student['dept_code']
                    session['section'] = db_student['section']
                    conn.close()
                    return redirect(url_for('student_dashboard'))
                else:
                    # Mismatch on credentials
                    conn.close()
                    return redirect(url_for('home'))
            else:
                # Dynamic registration of new student
                if student_name and department and section:
                    conn.execute('''
                    INSERT INTO student_login(student_name, roll_number, department, dept_code, class_year, section, email, password)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (student_name, roll_number, department, department, '2nd Year', section, f"{roll_number.lower()}@college.com", password))
                    conn.commit()
                    
                    session['user_id'] = roll_number
                    session['role'] = 'Student'
                    session['name'] = student_name
                    session['roll_number'] = roll_number
                    session['department'] = department
                    session['dept_code'] = department
                    session['section'] = section
                    conn.close()
                    return redirect(url_for('student_dashboard'))
            conn.close()
        return redirect(url_for('home'))

    elif role == 'Faculty':
        faculty_name = request.form.get('faculty_name')
        faculty_id = request.form.get('faculty_id')
        department = request.form.get('department')
        section = request.form.get('section')
        password = request.form.get('password')
        
        if faculty_id and password:
            conn = connect_db()
            db_faculty = conn.execute(
                "SELECT * FROM faculty_login WHERE faculty_id=?",
                (faculty_id,)
            ).fetchone()
            
            if db_faculty:
                # All fields MUST match logically
                if (match_strings(db_faculty['faculty_name'], faculty_name) and
                    (match_strings(db_faculty['dept_code'], department) or match_strings(db_faculty['department'], department)) and
                    match_strings(db_faculty['section'], section) and
                    db_faculty['password'].strip() == password.strip()):
                    
                    session['user_id'] = db_faculty['faculty_id']
                    session['role'] = 'Faculty'
                    session['name'] = db_faculty['faculty_name']
                    session['faculty_id'] = db_faculty['faculty_id']
                    session['dept_code'] = db_faculty['dept_code']
                    session['section'] = db_faculty['section']
                    conn.close()
                    return redirect(url_for('faculty_dashboard'))
                else:
                    conn.close()
                    return redirect(url_for('home'))
            else:
                # Register new faculty dynamically
                if faculty_name and department and section:
                    conn.execute('''
                    INSERT INTO faculty_login(faculty_name, faculty_id, department, dept_code, class_handling, section, password)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    ''', (faculty_name, faculty_id, department, department, '2nd Year', section, password))
                    conn.commit()
                    
                    session['user_id'] = faculty_id
                    session['role'] = 'Faculty'
                    session['name'] = faculty_name
                    session['faculty_id'] = faculty_id
                    session['dept_code'] = department
                    session['section'] = section
                    conn.close()
                    return redirect(url_for('faculty_dashboard'))
            conn.close()
        return redirect(url_for('home'))

    elif role == 'HOD':
        hod_name = request.form.get('hod_name')
        hod_id = request.form.get('hod_id')
        department = request.form.get('department')
        password = request.form.get('password')
        
        if hod_id and password:
            conn = connect_db()
            db_hod = conn.execute(
                "SELECT * FROM hod_login WHERE hod_id=?",
                (hod_id,)
            ).fetchone()
            
            if db_hod:
                # All fields MUST match logically
                if (match_strings(db_hod['hod_name'], hod_name) and
                    (match_strings(db_hod['dept_code'], department) or match_strings(db_hod['department'], department)) and
                    db_hod['password'].strip() == password.strip()):
                    
                    session['user_id'] = db_hod['hod_id']
                    session['role'] = 'HOD'
                    session['name'] = db_hod['hod_name']
                    session['hod_id'] = db_hod['hod_id']
                    session['dept_code'] = db_hod['dept_code']
                    conn.close()
                    return redirect(url_for('hod_dashboard'))
                else:
                    conn.close()
                    return redirect(url_for('home'))
            else:
                # Register new HOD dynamically
                if hod_name and department:
                    conn.execute('''
                    INSERT INTO hod_login(hod_name, hod_id, dept_code, password)
                    VALUES (?, ?, ?, ?)
                    ''', (hod_name, hod_id, department, password))
                    conn.commit()
                    
                    session['user_id'] = hod_id
                    session['role'] = 'HOD'
                    session['name'] = hod_name
                    session['hod_id'] = hod_id
                    session['dept_code'] = department
                    conn.close()
                    return redirect(url_for('hod_dashboard'))
            conn.close()
        return redirect(url_for('home'))

    elif role == 'Warden':
        warden_name = request.form.get('warden_name')
        password = request.form.get('password')
        
        if warden_name and password:
            conn = connect_db()
            db_warden = conn.execute(
                "SELECT * FROM warden_login WHERE warden_name=?",
                (warden_name,)
            ).fetchone()
            
            if db_warden:
                if db_warden['password'].strip() == password.strip():
                    session['user_id'] = db_warden['id']
                    session['role'] = 'Warden'
                    session['name'] = db_warden['warden_name']
                    conn.close()
                    return redirect(url_for('warden_dashboard'))
                else:
                    conn.close()
                    return redirect(url_for('home'))
            else:
                # Register new warden dynamically
                conn.execute('''
                INSERT INTO warden_login(warden_name, password)
                VALUES (?, ?)
                ''', (warden_name, password))
                conn.commit()
                
                db_warden = conn.execute(
                    "SELECT * FROM warden_login WHERE warden_name=?",
                    (warden_name,)
                ).fetchone()
                
                session['user_id'] = db_warden['id']
                session['role'] = 'Warden'
                session['name'] = db_warden['warden_name']
                conn.close()
                return redirect(url_for('warden_dashboard'))
        return redirect(url_for('home'))

    elif role == 'Admin':
        admin_name = request.form.get('admin_name')
        password = request.form.get('password')
        
        if admin_name and password:
            conn = connect_db()
            db_admin = conn.execute(
                "SELECT * FROM admin_users WHERE admin_name=?",
                (admin_name,)
            ).fetchone()
            
            if db_admin:
                if db_admin['password'].strip() == password.strip():
                    session['user_id'] = db_admin['id']
                    session['role'] = 'Admin'
                    session['name'] = db_admin['admin_name']
                    conn.close()
                    return redirect(url_for('admin_dashboard'))
                else:
                    conn.close()
                    return redirect(url_for('home'))
            else:
                # Register new admin dynamically
                conn.execute('''
                INSERT INTO admin_users(admin_name, password)
                VALUES (?, ?)
                ''', (admin_name, password))
                conn.commit()
                
                db_admin = conn.execute(
                    "SELECT * FROM admin_users WHERE admin_name=?",
                    (admin_name,)
                ).fetchone()
                
                session['user_id'] = db_admin['id']
                session['role'] = 'Admin'
                session['name'] = db_admin['admin_name']
                conn.close()
                return redirect(url_for('admin_dashboard'))
        return redirect(url_for('home'))

    return redirect(url_for('home'))

# STUDENT DASHBOARD

@app.route('/student-dashboard')
@login_required
def student_dashboard():
    if session.get('role') != 'Student':
        return redirect(url_for('home'))
    
    conn = connect_db()
    leave_requests = conn.execute(
        "SELECT * FROM leave_requests WHERE roll_number=? ORDER BY id DESC",
        (session['roll_number'],)
    ).fetchall()
    gate_requests = conn.execute(
        "SELECT * FROM gatepass_requests WHERE roll_number=? ORDER BY id DESC",
        (session['roll_number'],)
    ).fetchall()
    wardens = conn.execute("SELECT warden_name FROM warden_login").fetchall()
    conn.close()
    
    return render_template(
        'student-dashboard.html',
        name=session['name'],
        roll_number=session['roll_number'],
        department=session['department'],
        dept_code=session['dept_code'],
        section=session['section'],
        leave_requests=leave_requests,
        gate_requests=gate_requests,
        wardens=wardens
    )

# FACULTY DASHBOARD

@app.route('/faculty-dashboard')
@login_required
def faculty_dashboard():
    if session.get('role') != 'Faculty':
        return redirect(url_for('home'))

    conn = connect_db()

    # Show requests submitted to this specific faculty advisor
    leave_requests = conn.execute(
        "SELECT * FROM leave_requests WHERE status='Pending Faculty Approval' AND faculty_id=? ORDER BY id DESC",
        (session['faculty_id'],)
    ).fetchall()

    gate_requests = conn.execute(
        "SELECT * FROM gatepass_requests WHERE status='Pending Faculty Approval' AND faculty_id=? ORDER BY id DESC",
        (session['faculty_id'],)
    ).fetchall()

    conn.close()

    return render_template(
        'faculty-dashboard.html',
        name=session['name'],
        leave_requests=leave_requests,
        gate_requests=gate_requests
    )

# HOD DASHBOARD

@app.route('/hod-dashboard')
@login_required
def hod_dashboard():
    if session.get('role') != 'HOD':
        return redirect(url_for('home'))

    conn = connect_db()

    # Show requests submitted to this specific HOD
    leave_requests = conn.execute(
        "SELECT * FROM leave_requests WHERE status='Pending HOD Approval' AND hod_id=? ORDER BY id DESC",
        (session['hod_id'],)
    ).fetchall()

    gate_requests = conn.execute(
        "SELECT * FROM gatepass_requests WHERE status='Pending HOD Approval' AND hod_id=? ORDER BY id DESC",
        (session['hod_id'],)
    ).fetchall()

    conn.close()

    return render_template(
        'hod-dashboard.html',
        name=session['name'],
        leave_requests=leave_requests,
        gate_requests=gate_requests
    )

# WARDEN DASHBOARD

@app.route('/warden-dashboard')
@login_required
def warden_dashboard():
    if session.get('role') != 'Warden':
        return redirect(url_for('home'))

    conn = connect_db()

    hostel_requests = conn.execute(
        "SELECT * FROM gatepass_requests WHERE type='Hosteller' AND status='Pending Warden Approval' AND warden_id=? ORDER BY id DESC",
        (session['name'],)
    ).fetchall()

    conn.close()

    return render_template(
        'warden-dashboard.html',
        name=session['name'],
        hostel_requests=hostel_requests
    )

# ADMIN DASHBOARD

@app.route('/admin-dashboard')
@login_required
def admin_dashboard():
    if session.get('role') != 'Admin':
        return redirect(url_for('home'))

    conn = connect_db()

    all_leaves = conn.execute(
        "SELECT * FROM leave_requests ORDER BY id DESC"
    ).fetchall()

    all_gates = conn.execute(
        "SELECT * FROM gatepass_requests ORDER BY id DESC"
    ).fetchall()

    pending_gates = conn.execute(
        "SELECT * FROM gatepass_requests WHERE status='Pending Admin Approval' ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template(
        'admin-dashboard.html',
        name=session['name'],
        leaves=all_leaves,
        gates=all_gates,
        pending_gates=pending_gates
    )

# LEAVE FORM PAGE

@app.route('/leave-form')
@login_required
def leave_form():
    return render_template('leave-form.html')

# DAY SCHOLAR PAGE

@app.route('/dayscholar-form')
@login_required
def dayscholar_form():
    return render_template('dayscholar-form.html')

# HOSTELLER PAGE

@app.route('/hosteller-form')
@login_required
def hosteller_form():
    conn = connect_db()
    wardens = conn.execute("SELECT warden_name FROM warden_login").fetchall()
    conn.close()
    return render_template('hosteller-form.html', wardens=wardens)

# SUBMIT LEAVE

@app.route('/submit-leave', methods=['POST'])
@login_required
def submit_leave():

    data = request.form
    
    # Get faculty and HOD info from form
    faculty_id = data.get('faculty_id', '')
    hod_id = data.get('hod_id', '')

    conn = connect_db()

    conn.execute('''

    INSERT INTO leave_requests(
        student_name,
        roll_number,
        department,
        dept_code,
        year_class,
        section,
        reason,
        from_date,
        to_date,
        parent_contact,
        status,
        submitted_date,
        faculty_id,
        hod_id
    )

    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

    ''',(

        data.get('student_name', session.get('name')),
        data.get('roll_number', session.get('roll_number')),
        data.get('department', session.get('department')),
        data.get('department', session.get('dept_code', '')),
        data.get('year_class', ''),
        data.get('section', session.get('section', '')),
        data['reason'],
        data['from_date'],
        data['to_date'],
        data.get('parent_contact', ''),
        'Pending Faculty Approval',
        datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        faculty_id,
        hod_id

    ))

    conn.commit()
    conn.close()

    return redirect(url_for('student_dashboard'))

# SUBMIT GATEPASS

@app.route('/submit-gatepass', methods=['POST'])
@login_required
def submit_gatepass():

    data = request.form

    # Combine date and time for out_time and return_time
    out_date = data.get('out_date', '')
    out_time = data.get('out_time', '')
    return_date = data.get('return_date', '')
    return_time = data.get('return_time', '')
    
    # Handle both old format (single datetime fields) and new format (separate date/time)
    if not out_date and 'out_time' in data:
        # For day scholar form which uses single time field
        out_datetime = data.get('out_time', '')
        return_datetime = data.get('return_time', '')
    else:
        # For hosteller form which uses separate date/time
        out_datetime = f"{out_date} {out_time}" if (out_date and out_time) else ""
        return_datetime = f"{return_date} {return_time}" if (return_date and return_time) else ""

    conn = connect_db()

    conn.execute('''

    INSERT INTO gatepass_requests(
        student_name,
        roll_number,
        department,
        dept_code,
        year_class,
        section,
        type,
        reason,
        out_date,
        out_time,
        return_date,
        return_time,
        parent_contact,
        status,
        submitted_date,
        faculty_id,
        hod_id,
        warden_id
    )

    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

    ''',(

        data.get('student_name', session.get('name')),
        data.get('roll_number', session.get('roll_number')),
        data.get('department', session.get('department')),
        data.get('department', session.get('dept_code', '')),
        data.get('year_class', ''),
        data.get('section', session.get('section', '')),
        data['type'],
        data['reason'],
        out_date,
        out_time,
        return_date,
        return_time,
        data.get('parent_contact', ''),
        'Pending Faculty Approval',
        datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        data.get('faculty_id', ''),
        data.get('hod_id', ''),
        data.get('warden_name', '')

    ))

    conn.commit()
    conn.close()

    return redirect(url_for('student_dashboard'))

# FACULTY APPROVAL

@app.route('/faculty-approve/<int:id>/<request_type>')
@login_required
def faculty_approve(id, request_type):
    if session.get('role') != 'Faculty':
        return redirect(url_for('home'))

    conn = connect_db()

    if request_type == 'leave':

        conn.execute(
            "UPDATE leave_requests SET status='Pending HOD Approval' WHERE id=?",
            (id,)
        )

    else:

        conn.execute(
            "UPDATE gatepass_requests SET status='Pending HOD Approval' WHERE id=?",
            (id,)
        )

    conn.commit()
    conn.close()

    return redirect(url_for('faculty_dashboard'))

@app.route('/faculty-reject/<int:id>/<request_type>', methods=['POST'])
@login_required
def faculty_reject(id, request_type):
    if session.get('role') != 'Faculty':
        return redirect(url_for('home'))

    conn = connect_db()

    if request_type == 'leave':

        conn.execute(

            "UPDATE leave_requests SET status='Rejected by Faculty' WHERE id=?",

            (id,)
        )

    else:

        conn.execute(

            "UPDATE gatepass_requests SET status='Rejected by Faculty' WHERE id=?",

            (id,)
        )

    conn.commit()
    conn.close()

    return redirect(url_for('faculty_dashboard'))

# HOD APPROVAL

@app.route('/hod-approve/<int:id>/<request_type>')
@login_required
def hod_approve(id, request_type):
    if session.get('role') != 'HOD':
        return redirect(url_for('home'))

    conn = connect_db()

    if request_type == 'leave':

        conn.execute(
            "UPDATE leave_requests SET status='Approved' WHERE id=?",
            (id,)
        )

    else:

        request_obj = conn.execute(
            "SELECT * FROM gatepass_requests WHERE id=?",
            (id,)
        ).fetchone()

        if request_obj['type'] == 'Hosteller':

            conn.execute(
                "UPDATE gatepass_requests SET status='Pending Warden Approval' WHERE id=?",
                (id,)
            )

        else:

            conn.execute(
                "UPDATE gatepass_requests SET status='Pending Admin Approval' WHERE id=?",
                (id,)
            )

    conn.commit()
    conn.close()

    return redirect(url_for('hod_dashboard'))

@app.route('/hod-reject/<int:id>/<request_type>', methods=['POST'])
@login_required
def hod_reject(id, request_type):
    if session.get('role') != 'HOD':
        return redirect(url_for('home'))

    conn = connect_db()

    if request_type == 'leave':
        conn.execute(
            "UPDATE leave_requests SET status='Rejected by HOD' WHERE id=?",
            (id,)
        )
    else:
        conn.execute(
            "UPDATE gatepass_requests SET status='Rejected by HOD' WHERE id=?",
            (id,)
        )

    conn.commit()
    conn.close()

    return redirect(url_for('hod_dashboard'))

# WARDEN APPROVAL

@app.route('/warden-approve/<int:id>')
@login_required
def warden_approve(id):
    if session.get('role') != 'Warden':
        return redirect(url_for('home'))

    conn = connect_db()

    conn.execute(
        "UPDATE gatepass_requests SET status='Pending Admin Approval' WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('warden_dashboard'))

@app.route('/warden-reject/<int:id>', methods=['POST'])
@app.route('/warden-reject/<int:id>/<request_type>', methods=['POST'])
@login_required
def warden_reject(id, request_type=None):
    if session.get('role') != 'Warden':
        return redirect(url_for('home'))

    conn = connect_db()

    conn.execute(
        "UPDATE gatepass_requests SET status='Rejected by Warden' WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('warden_dashboard'))

# ADMIN APPROVAL & REJECTION

@app.route('/admin-approve/<int:id>')
@login_required
def admin_approve(id):
    if session.get('role') != 'Admin':
        return redirect(url_for('home'))

    conn = connect_db()

    conn.execute(
        "UPDATE gatepass_requests SET status='Approved' WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('admin_dashboard'))

@app.route('/admin-reject/<int:id>', methods=['POST'])
@app.route('/admin-reject/<int:id>/<request_type>', methods=['POST'])
@login_required
def admin_reject(id, request_type=None):
    if session.get('role') != 'Admin':
        return redirect(url_for('home'))

    conn = connect_db()

    conn.execute(
        "UPDATE gatepass_requests SET status='Rejected by Admin' WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('admin_dashboard'))

# GENERATE LEAVE APPROVAL PDF

@app.route('/download-leave-letter/<int:id>')
@login_required
def download_leave_letter(id):
    conn = connect_db()
    leave = conn.execute(
        "SELECT * FROM leave_requests WHERE id=?",
        (id,)
    ).fetchone()
    conn.close()

    if not leave or leave['status'] != 'Approved':
        return redirect(url_for('student_dashboard'))

    # Create PDF in memory
    pdf_buffer = BytesIO()
    doc = SimpleDocTemplate(pdf_buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    elements = []

    # Title
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#1e3c72'),
        spaceAfter=30,
        alignment=1
    )
    elements.append(Paragraph("LEAVE APPROVAL LETTER", title_style))
    elements.append(Spacer(1, 0.3*inch))

    # Content
    content_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        spaceAfter=12
    )

    elements.append(Paragraph(f"<b>Student Name:</b> {leave['student_name']}", content_style))
    elements.append(Paragraph(f"<b>Roll Number:</b> {leave['roll_number']}", content_style))
    elements.append(Paragraph(f"<b>Department:</b> {leave['department']}", content_style))
    elements.append(Paragraph(f"<b>Leave Period:</b> {leave['from_date']} to {leave['to_date']}", content_style))
    elements.append(Paragraph(f"<b>Reason:</b> {leave['reason']}", content_style))
    elements.append(Spacer(1, 0.2*inch))

    elements.append(Paragraph("<b>This leave has been officially approved and sanctioned.</b>", content_style))
    elements.append(Spacer(1, 0.2*inch))
    elements.append(Paragraph(f"<i>Approval Date: {datetime.now().strftime('%d-%m-%Y')}</i>", content_style))

    doc.build(elements)

    pdf_buffer.seek(0)
    return send_file(
        pdf_buffer,
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f"leave_letter_{id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    )

# GENERATE GATE PASS PDF

@app.route('/download-gatepass/<int:id>')
@login_required
def download_gatepass(id):
    conn = connect_db()
    gatepass = conn.execute(
        "SELECT * FROM gatepass_requests WHERE id=?",
        (id,)
    ).fetchone()
    conn.close()

    if not gatepass or gatepass['status'] != 'Approved':
        if session.get('role') == 'Student':
            return redirect(url_for('student_dashboard'))
        return redirect(url_for('admin_dashboard'))

    # Create PDF in memory
    pdf_buffer = BytesIO()
    doc = SimpleDocTemplate(pdf_buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    elements = []

    # Title
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#1e3c72'),
        spaceAfter=30,
        alignment=1
    )
    elements.append(Paragraph("E-GATE PASS", title_style))
    elements.append(Spacer(1, 0.3*inch))

    # Content
    content_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        spaceAfter=12
    )

    elements.append(Paragraph(f"<b>Student Name:</b> {gatepass['student_name']}", content_style))
    elements.append(Paragraph(f"<b>Roll Number:</b> {gatepass['roll_number']}", content_style))
    elements.append(Paragraph(f"<b>Department:</b> {gatepass['department']}", content_style))
    elements.append(Paragraph(f"<b>Gate Pass Type:</b> {gatepass['type']}", content_style))
    elements.append(Paragraph(f"<b>Out Time:</b> {gatepass['out_time']}", content_style))
    elements.append(Paragraph(f"<b>Return Time:</b> {gatepass['return_time']}", content_style))
    elements.append(Paragraph(f"<b>Reason:</b> {gatepass['reason']}", content_style))
    elements.append(Spacer(1, 0.2*inch))

    elements.append(Paragraph("<b>This gate pass has been officially approved and authorized.</b>", content_style))
    elements.append(Spacer(1, 0.2*inch))
    elements.append(Paragraph(f"<i>Approval Date: {datetime.now().strftime('%d-%m-%Y')}</i>", content_style))

    doc.build(elements)

    pdf_buffer.seek(0)
    return send_file(
        pdf_buffer,
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f"gatepass_{gatepass['type'].replace(' ', '_')}_{id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    )

# LOGOUT

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)