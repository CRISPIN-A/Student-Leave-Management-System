# 🎓 College Leave & Gate Pass Management System
## Multi-Department Edition (Auto-Fill + Department Routing)

A full-stack web application for managing student leave requests and gate pass approvals with a multi-level, department-aware workflow.

## Key Features

- ✅ Multiple departments (CS, EC, ME, CE)
- ✅ Section-wise faculty advisors
- ✅ Department-specific HODs
- ✅ Automatic routing: Student → Faculty → HOD (→ Warden for hostellers)
- ✅ Auto-filled faculty and HOD names in student forms
- ✅ Department and section isolation in dashboards
- ✅ PDF generation for approved leave letters and gate passes

## Tech Stack

- Backend: Flask (Python)
- Frontend: HTML, CSS, JavaScript
- Database: SQLite3
- PDF: ReportLab

## Quick Start

1. Create virtual environment and install dependencies
2. Initialize database
3. Run server
4. Open http://127.0.0.1:5000

## Test Credentials

### Students (Roll / Password)
- CS001 / pass123 (CS - Section A)
- CS002 / pass123 (CS - Section A)
- EC001 / pass123 (EC - Section B)
- ME001 / pass123 (ME - Section A)

### Faculty (Faculty ID / Password)
- FAC_CS_A / fac123 (CS - Section A)
- FAC_CS_B / fac123 (CS - Section B)
- FAC_EC_A / fac123 (EC - Section A)
- FAC_ME_A / fac123 (ME - Section A)

### HODs (HOD ID / Password)
- HOD_CS / hod123 (Computer Science)
- HOD_EC / hod123 (Electronics)
- HOD_ME / hod123 (Mechanical)
- HOD_CE / hod123 (Civil)

### Others
- Admin / admin123
- Warden / warden123

## Approval Workflow

### Leave Requests
Student → Faculty (section) → HOD (dept) → Approved → PDF

### Gate Pass (Day Scholar)
Student → Faculty (section) → HOD (dept) → Approved → PDF

### Gate Pass (Hosteller)
Student → Faculty (section) → HOD (dept) → Warden → Approved → PDF

## Auto-Fill Behavior

When a student opens a form, the system:
- Detects the student’s department and section
- Fetches the correct faculty advisor and HOD via API
- Auto-populates the form (read-only fields)
- Stores approver IDs in hidden fields for tracking

## API Endpoints (Auto-Fill)

- GET /api/get-departments
- GET /api/get-sections/<dept_code>
- GET /api/get-faculty/<dept_code>/<section>
- GET /api/get-hod/<dept_code>

## Project Structure

leave management/
├── app.py
├── create_db.py
├── college.db
├── static/
│   ├── style.css
│   └── script.js
└── templates/
    ├── index.html
    ├── student-dashboard.html
    ├── faculty-dashboard.html
    ├── hod-dashboard.html
    ├── warden-dashboard.html
    ├── admin-dashboard.html
    ├── leave-form.html
    ├── dayscholar-form.html
    └── hosteller-form.html

## Troubleshooting

- If port 5000 is in use, stop the existing process and retry.
- If the database looks empty, re-run create_db.py.

---

Last Updated: May 20, 2026
