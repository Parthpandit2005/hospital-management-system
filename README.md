# Hospital Management System Backend

A comprehensive backend system for hospital management built with Flask and SQLAlchemy.

## Features

- **Patient Management**: Create, read, update, delete patient records
- **Doctor Management**: Manage doctors and their availability
- **Appointment Scheduling**: Schedule and manage patient appointments
- **Department Management**: Organize doctors by departments
- **Staff Management**: Track hospital staff and their roles
- **RESTful API**: Complete REST API for all operations
- **Database**: SQLite database with SQLAlchemy ORM
- **CORS Support**: Cross-origin requests enabled

## Project Structure

```
hospital_management/
├── app.py                      # Main Flask application
├── config.py                   # Configuration settings
├── models.py                   # Database models
├── init_db.py                  # Database initialization script
├── routes_patients.py          # Patient endpoints
├── routes_doctors.py           # Doctor endpoints
├── routes_appointments.py      # Appointment endpoints
├── routes_departments.py       # Department endpoints
├── routes_staff.py             # Staff endpoints
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Steps

1. **Navigate to project directory**
   ```bash
   cd "hospital management"
   ```

2. **Create virtual environment** (optional but recommended)
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Linux/Mac:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize database**
   ```bash
   python init_db.py
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

The server will start at `http://localhost:5000`

## API Endpoints

### Health & Documentation
- `GET /api` - API documentation
- `GET /api/health` - Health check
- `GET /api/statistics` - System statistics

### Patients
- `GET /api/patients` - Get all patients (paginated)
- `GET /api/patients/<id>` - Get specific patient
- `POST /api/patients` - Create new patient
- `PUT /api/patients/<id>` - Update patient
- `DELETE /api/patients/<id>` - Delete patient
- `GET /api/patients/search?query=<term>` - Search patients

### Doctors
- `GET /api/doctors` - Get all doctors (paginated)
- `GET /api/doctors/<id>` - Get specific doctor
- `POST /api/doctors` - Create new doctor
- `PUT /api/doctors/<id>` - Update doctor
- `DELETE /api/doctors/<id>` - Delete doctor
- `GET /api/doctors/specialization/<spec>` - Get doctors by specialization
- `GET /api/doctors/available` - Get available doctors

### Appointments
- `GET /api/appointments` - Get all appointments (paginated)
- `GET /api/appointments/<id>` - Get specific appointment
- `POST /api/appointments` - Create new appointment
- `PUT /api/appointments/<id>` - Update appointment
- `PUT /api/appointments/<id>/cancel` - Cancel appointment
- `PUT /api/appointments/<id>/complete` - Complete appointment
- `DELETE /api/appointments/<id>` - Delete appointment
- `GET /api/appointments/upcoming` - Get upcoming appointments

### Departments
- `GET /api/departments` - Get all departments (paginated)
- `GET /api/departments/<id>` - Get specific department
- `POST /api/departments` - Create new department
- `PUT /api/departments/<id>` - Update department
- `DELETE /api/departments/<id>` - Delete department

### Staff
- `GET /api/staff` - Get all staff (paginated)
- `GET /api/staff/<id>` - Get specific staff
- `POST /api/staff` - Create new staff
- `PUT /api/staff/<id>` - Update staff
- `DELETE /api/staff/<id>` - Delete staff
- `GET /api/staff/department/<dept>` - Get staff by department

## Example API Requests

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
    "emergency_contact": "Jane Doe",
    "emergency_contact_phone": "555-5678"
  }'
```

### Create an Appointment
```bash
curl -X POST http://localhost:5000/api/appointments \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": 1,
    "doctor_id": 1,
    "appointment_date": "2026-03-10 10:30:00",
    "duration_minutes": 30,
    "reason_for_visit": "Regular checkup"
  }'
```

### Get All Doctors
```bash
curl http://localhost:5000/api/doctors?page=1&per_page=10
```

### Update a Doctor
```bash
curl -X PUT http://localhost:5000/api/doctors/1 \
  -H "Content-Type: application/json" \
  -d '{
    "experience_years": 16,
    "is_available": true
  }'
```

## Database Models

### Patient
- id, name, email, phone, date_of_birth, gender, address, medical_history, blood_group, emergency_contact, emergency_contact_phone, is_active

### Doctor
- id, name, email, phone, specialization, department_id, license_number, experience_years, is_available

### Appointment
- id, patient_id, doctor_id, appointment_date, duration_minutes, reason_for_visit, status, notes, prescription, diagnosis

### Department
- id, name, description, head_of_department

### Staff
- id, name, email, phone, position, department, employee_id, date_of_joining, salary, is_active

## Features Detail

### Pagination
Most list endpoints support pagination:
- `page`: Page number (default: 1)
- `per_page`: Items per page (default: 10)

### Filtering
Endpoint support various filters:
- Patient filters: `is_active`
- Doctor filters: `department_id`, `is_available`
- Appointment filters: `patient_id`, `doctor_id`, `status`
- Staff filters: `department`, `position`, `is_active`

### Error Handling
All endpoints return appropriate HTTP status codes:
- 200: Success
- 201: Created
- 400: Bad request
- 404: Not found
- 409: Conflict
- 500: Server error

## Configuration

Edit `config.py` to modify:
- Database URL
- Debug mode
- Server settings

## Future Enhancements

- Authentication and authorization
- Advanced search and filtering
- Reports and analytics
- Billing and invoicing
- Medical records storage
- Email notifications
- SMS alerts

## Support

For issues or questions, please contact the development team.

## License

This project is available for use in healthcare management systems.
