"""
Database initialization script
Run this to create the database and add sample data
"""
from app import create_app
from models import db, Department, Doctor, Patient, Appointment, Staff
from datetime import datetime, timedelta

def init_database():
    """Initialize database with sample data"""
    app = create_app()
    
    with app.app_context():
        # Create all tables
        db.create_all()
        
        # Check if data already exists
        if Department.query.first():
            print("Database already initialized!")
            return
        
        print("Creating database tables...")
        
        # Create departments
        departments = [
            Department(
                name='Cardiology',
                description='Heart and cardiovascular diseases',
                head_of_department='Dr. John Smith'
            ),
            Department(
                name='Neurology',
                description='Brain and nervous system disorders',
                head_of_department='Dr. Sarah Johnson'
            ),
            Department(
                name='Orthopedics',
                description='Bone and joint disorders',
                head_of_department='Dr. Michael Brown'
            ),
            Department(
                name='Pediatrics',
                description='Child health and diseases',
                head_of_department='Dr. Emily Davis'
            ),
            Department(
                name='General Medicine',
                description='General medical care',
                head_of_department='Dr. Robert Wilson'
            )
        ]
        
        db.session.add_all(departments)
        db.session.commit()
        print(f"✓ Created {len(departments)} departments")
        
        # Create doctors
        doctors = [
            Doctor(
                name='Dr. John Smith',
                email='john.smith@hospital.com',
                phone='555-0101',
                specialization='Cardiology',
                department_id=1,
                license_number='LIC001',
                experience_years=15,
                is_available=True
            ),
            Doctor(
                name='Dr. Sarah Johnson',
                email='sarah.johnson@hospital.com',
                phone='555-0102',
                specialization='Neurology',
                department_id=2,
                license_number='LIC002',
                experience_years=12,
                is_available=True
            ),
            Doctor(
                name='Dr. Michael Brown',
                email='michael.brown@hospital.com',
                phone='555-0103',
                specialization='Orthopedics',
                department_id=3,
                license_number='LIC003',
                experience_years=10,
                is_available=True
            ),
            Doctor(
                name='Dr. Emily Davis',
                email='emily.davis@hospital.com',
                phone='555-0104',
                specialization='Pediatrics',
                department_id=4,
                license_number='LIC004',
                experience_years=8,
                is_available=True
            ),
            Doctor(
                name='Dr. Robert Wilson',
                email='robert.wilson@hospital.com',
                phone='555-0105',
                specialization='General Medicine',
                department_id=5,
                license_number='LIC005',
                experience_years=20,
                is_available=True
            )
        ]
        
        db.session.add_all(doctors)
        db.session.commit()
        print(f"✓ Created {len(doctors)} doctors")
        
        # Create patients
        patients = [
            Patient(
                name='James Anderson',
                email='james.anderson@email.com',
                phone='555-1001',
                date_of_birth=datetime(1980, 5, 15).date(),
                gender='Male',
                address='123 Main St, City, State',
                blood_group='O+',
                emergency_contact='Mary Anderson',
                emergency_contact_phone='555-1002',
                is_active=True
            ),
            Patient(
                name='Lisa Martinez',
                email='lisa.martinez@email.com',
                phone='555-1003',
                date_of_birth=datetime(1990, 7, 22).date(),
                gender='Female',
                address='456 Oak Ave, City, State',
                blood_group='A+',
                emergency_contact='Carlos Martinez',
                emergency_contact_phone='555-1004',
                is_active=True
            ),
            Patient(
                name='David Taylor',
                email='david.taylor@email.com',
                phone='555-1005',
                date_of_birth=datetime(1975, 3, 10).date(),
                gender='Male',
                address='789 Pine Rd, City, State',
                blood_group='B+',
                emergency_contact='Jennifer Taylor',
                emergency_contact_phone='555-1006',
                is_active=True
            ),
            Patient(
                name='Rachel Green',
                email='rachel.green@email.com',
                phone='555-1007',
                date_of_birth=datetime(1995, 11, 5).date(),
                gender='Female',
                address='321 Elm St, City, State',
                blood_group='AB+',
                emergency_contact='Monica Geller',
                emergency_contact_phone='555-1008',
                is_active=True
            )
        ]
        
        db.session.add_all(patients)
        db.session.commit()
        print(f"✓ Created {len(patients)} patients")
        
        # Create appointments
        now = datetime.now()
        appointments = [
            Appointment(
                patient_id=1,
                doctor_id=1,
                appointment_date=now + timedelta(days=1, hours=10),
                duration_minutes=30,
                reason_for_visit='Heart checkup',
                status='scheduled'
            ),
            Appointment(
                patient_id=2,
                doctor_id=2,
                appointment_date=now + timedelta(days=2, hours=14),
                duration_minutes=45,
                reason_for_visit='Migraine consultation',
                status='scheduled'
            ),
            Appointment(
                patient_id=3,
                doctor_id=3,
                appointment_date=now + timedelta(days=3, hours=11),
                duration_minutes=30,
                reason_for_visit='Knee pain',
                status='scheduled'
            ),
            Appointment(
                patient_id=4,
                doctor_id=4,
                appointment_date=now + timedelta(days=1, hours=15),
                duration_minutes=30,
                reason_for_visit='Child vaccination',
                status='scheduled'
            )
        ]
        
        db.session.add_all(appointments)
        db.session.commit()
        print(f"✓ Created {len(appointments)} appointments")
        
        # Create staff
        staff = [
            Staff(
                name='Jennifer White',
                email='jennifer.white@hospital.com',
                phone='555-2001',
                position='Nurse',
                department='Cardiology',
                employee_id='EMP001',
                date_of_joining=datetime(2020, 1, 15).date(),
                salary=45000.00,
                is_active=True
            ),
            Staff(
                name='Mark Johnson',
                email='mark.johnson@hospital.com',
                phone='555-2002',
                position='Technician',
                department='Radiology',
                employee_id='EMP002',
                date_of_joining=datetime(2019, 6, 1).date(),
                salary=40000.00,
                is_active=True
            ),
            Staff(
                name='Angela Lee',
                email='angela.lee@hospital.com',
                phone='555-2003',
                position='Receptionist',
                department='General',
                employee_id='EMP003',
                date_of_joining=datetime(2021, 3, 10).date(),
                salary=30000.00,
                is_active=True
            ),
            Staff(
                name='Thomas Harris',
                email='thomas.harris@hospital.com',
                phone='555-2004',
                position='Lab Technician',
                department='Laboratory',
                employee_id='EMP004',
                date_of_joining=datetime(2018, 9, 20).date(),
                salary=42000.00,
                is_active=True
            )
        ]
        
        db.session.add_all(staff)
        db.session.commit()
        print(f"✓ Created {len(staff)} staff members")
        
        print("\n✓ Database initialized successfully!")
        print("\nSample Data Created:")
        print(f"  - Departments: {len(departments)}")
        print(f"  - Doctors: {len(doctors)}")
        print(f"  - Patients: {len(patients)}")
        print(f"  - Appointments: {len(appointments)}")
        print(f"  - Staff: {len(staff)}")

if __name__ == '__main__':
    init_database()
