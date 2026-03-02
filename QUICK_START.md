# Hospital Management System - Quick Start Guide

## System Overview
A complete backend hospital management system built with Flask and SQLAlchemy. The system includes:
- Patient management with medical history
- Doctor and department management
- Appointment scheduling system
- Hospital staff management
- RESTful API with proper error handling
- SQLite database with ORM

## Installation & Setup (Completed)

### Step 1: Dependencies Installed ✓
```
Flask==2.3.3
Flask-SQLAlchemy==3.0.5
Flask-CORS==4.0.0
python-dotenv==1.0.0
Werkzeug==2.3.7
```

### Step 2: Database Initialized ✓
Sample data created:
- 5 Departments (Cardiology, Neurology, Orthopedics, Pediatrics, General Medicine)
- 5 Doctors with full credentials
- 4 Patients with complete medical records
- 4 Pre-scheduled Appointments
- 4 Staff members

### Step 3: Server Running ✓
Flask development server started on http://localhost:5000

## API Structure

### Core Modules
1. **app.py** - Main Flask application and endpoints
2. **models.py** - Database models (Patient, Doctor, Appointment, Department, Staff)
3. **config.py** - Configuration settings
4. **routes_patients.py** - Patient CRUD operations
5. **routes_doctors.py** - Doctor management
6. **routes_appointments.py** - Appointment scheduling
7. **routes_departments.py** - Department management
8. **routes_staff.py** - Staff management

## Available Endpoints

### Base URLs
- Health Check: `/api/health`
- API Docs: `/api`
- Statistics: `/api/statistics`

### Patients (/api/patients)
- GET / - List all patients (paginated)
- GET /<id> - Get specific patient
- POST / - Create new patient
- PUT /<id> - Update patient
- DELETE /<id> - Delete patient
- GET /search?query=<term> - Search patients

### Doctors (/api/doctors)
- GET / - List all doctors
- GET /<id> - Get specific doctor
- POST / - Create new doctor
- PUT /<id> - Update doctor
- DELETE /<id> - Delete doctor
- GET /available - Get available doctors
- GET /specialization/<spec> - Doctors by specialty

### Appointments (/api/appointments)
- GET / - List appointments
- GET /<id> - Get appointment details
- POST / - Book appointment
- PUT /<id> - Update appointment
- PUT /<id>/complete - Mark as completed
- PUT /<id>/cancel - Cancel appointment
- DELETE /<id> - Delete appointment
- GET /upcoming - Get upcoming appointments

### Departments (/api/departments)
- GET / - List departments
- GET /<id> - Get department with doctors
- POST / - Create department
- PUT /<id> - Update department
- DELETE /<id> - Delete department

### Staff (/api/staff)
- GET / - List all staff
- GET /<id> - Get staff member
- POST / - Create staff
- PUT /<id> - Update staff
- DELETE /<id> - Delete staff
- GET /department/<dept> - Get staff by department

## Test Results ✓

All API tests passed:
```
✓ Health Check (200)
✓ API Documentation (200)
✓ System Statistics (200)
✓ Get All Departments (200)
✓ Get Department (200)
✓ Get All Doctors (200)
✓ Get Available Doctors (200)
✓ Get All Patients (200)
✓ Get Specific Patient (200)
✓ Search Patients (200)
✓ Create New Patient (201)
✓ Update Patient (200)
✓ Get All Appointments (200)
✓ Get Upcoming Appointments (200)
✓ Create New Appointment (201)
✓ Get All Staff (200)
✓ Create New Staff (201)
✓ Error Handling (404 & 400 as expected)
```

## Database Schema

### Patient Table
- id, name, email, phone, date_of_birth, gender, address, medical_history, blood_group, emergency_contact, emergency_contact_phone, is_active

### Doctor Table
- id, name, email, phone, specialization, department_id, license_number, experience_years, is_available

### Appointment Table
- id, patient_id, doctor_id, appointment_date, duration_minutes, reason_for_visit, status, notes, prescription, diagnosis

### Department Table
- id, name, description, head_of_department

### Staff Table
- id, name, email, phone, position, department, employee_id, date_of_joining, salary, is_active

## Example API Usage

### Create a Patient
```bash
curl -X POST http://localhost:5000/api/patients \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "555-1234",
    "gender": "Male",
    "blood_group": "O+",
    "emergency_contact": "Jane Doe"
  }'
```

### Get All Doctors
```bash
curl http://localhost:5000/api/doctors?page=1&per_page=10
```

### Create an Appointment
```bash
curl -X POST http://localhost:5000/api/appointments \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": 1,
    "doctor_id": 1,
    "appointment_date": "2026-03-10 10:30:00",
    "reason_for_visit": "Regular checkup"
  }'
```

### Get Statistics
```bash
curl http://localhost:5000/api/statistics
```

## Features

✓ Complete CRUD operations for all entities
✓ Pagination support on list endpoints
✓ Advanced filtering and search capabilities
✓ Appointment status tracking (scheduled, completed, cancelled, no_show)
✓ Doctor availability management
✓ Patient medical history tracking
✓ Staff management with roles
✓ RESTful API design
✓ Error handling with proper HTTP status codes
✓ CORS enabled for frontend integration
✓ Sample data pre-loaded
✓ Database relationships and constraints

## System Administration

### Run the Application
```bash
cd "d:\hospital management"
python app.py
```

### Initialize Database (if needed)
```bash
python init_db.py
```

### Run API Tests
```bash
python test_api.py
```

### Database File
Location: `d:\hospital management\hospital_management.db`

## Configuration

Environment variables (in .env):
```
FLASK_APP=app.py
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-change-in-production
DATABASE_URL=sqlite:///hospital_management.db
```

## Production Recommendations

Before deploying to production:
1. Change SECRET_KEY in config.py
2. Set FLASK_ENV to production
3. Switch database to PostgreSQL or MySQL
4. Add authentication system (JWT, OAuth)
5. Enable HTTPS/SSL
6. Add rate limiting
7. Implement audit logging
8. Add backup strategies

## Support & Maintenance

- Database file location: hospital_management.db (automatically created)
- Logs are printed to console in development mode
- All errors are returned as JSON with descriptive messages
- Server runs on port 5000 by default

## Next Steps

1. Connect with frontend application (web, mobile, desktop)
2. Add user authentication and authorization
3. Implement billing and invoicing system
4. Add medical records storage
5. Implement notifications (email, SMS)
6. Add reporting and analytics
7. Set up automated backups
8. Implement advanced search features

---

System Status: ✓ READY FOR USE

All components installed, database initialized, and API fully functional.
