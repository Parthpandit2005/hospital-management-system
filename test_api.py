"""
Test script for Hospital Management System API
Tests all major endpoints
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = 'http://localhost:5000/api'

def print_result(test_name, response):
    """Print test result"""
    status = "✓ PASS" if response.status_code < 400 else "✗ FAIL"
    print(f"{status} - {test_name} (Status: {response.status_code})")
    if response.status_code >= 400:
        try:
            print(f"  Error: {response.json()}")
        except:
            print(f"  Response: {response.text}")

def test_api():
    """Test all API endpoints"""
    print("\n" + "="*60)
    print("HOSPITAL MANAGEMENT SYSTEM - API TESTS")
    print("="*60 + "\n")
    
    # Test 1: Health Check
    print("1. HEALTH & DOCUMENTATION TESTS")
    print("-" * 60)
    response = requests.get(f'{BASE_URL}/health')
    print_result("Health Check", response)
    
    response = requests.get(f'{BASE_URL}')
    print_result("API Documentation", response)
    
    response = requests.get(f'{BASE_URL}/statistics')
    print_result("System Statistics", response)
    
    # Test 2: Departments
    print("\n2. DEPARTMENT TESTS")
    print("-" * 60)
    
    # Get all departments
    response = requests.get(f'{BASE_URL}/departments')
    print_result("Get All Departments", response)
    if response.status_code == 200:
        dept_id = response.json()['departments'][0]['id'] if response.json()['departments'] else None
        if dept_id:
            response = requests.get(f'{BASE_URL}/departments/{dept_id}')
            print_result(f"Get Department {dept_id}", response)
    
    # Test 3: Doctors
    print("\n3. DOCTOR TESTS")
    print("-" * 60)
    
    response = requests.get(f'{BASE_URL}/doctors')
    print_result("Get All Doctors", response)
    
    response = requests.get(f'{BASE_URL}/doctors/available')
    print_result("Get Available Doctors", response)
    
    # Test 4: Patients
    print("\n4. PATIENT TESTS")
    print("-" * 60)
    
    response = requests.get(f'{BASE_URL}/patients')
    print_result("Get All Patients", response)
    
    if response.status_code == 200:
        patients = response.json()['patients']
        if patients:
            patient_id = patients[0]['id']
            response = requests.get(f'{BASE_URL}/patients/{patient_id}')
            print_result(f"Get Patient {patient_id}", response)
            
            response = requests.get(f'{BASE_URL}/patients/search?query={patients[0]["name"]}')
            print_result(f"Search Patients by name", response)
    
    # Create a new patient
    new_patient = {
        'name': 'Test Patient',
        'email': f'test.patient.{datetime.now().timestamp()}@test.com',
        'phone': '555-9999',
        'gender': 'Male',
        'blood_group': 'O+',
        'emergency_contact': 'Test Contact'
    }
    response = requests.post(f'{BASE_URL}/patients', json=new_patient)
    print_result("Create New Patient", response)
    new_patient_id = response.json().get('patient', {}).get('id')
    
    if new_patient_id:
        # Update patient
        update_data = {'phone': '555-8888'}
        response = requests.put(f'{BASE_URL}/patients/{new_patient_id}', json=update_data)
        print_result(f"Update Patient {new_patient_id}", response)
    
    # Test 5: Appointments
    print("\n5. APPOINTMENT TESTS")
    print("-" * 60)
    
    response = requests.get(f'{BASE_URL}/appointments')
    print_result("Get All Appointments", response)
    
    response = requests.get(f'{BASE_URL}/appointments/upcoming')
    print_result("Get Upcoming Appointments", response)
    
    # Get first patient and doctor for appointment
    response_patients = requests.get(f'{BASE_URL}/patients')
    response_doctors = requests.get(f'{BASE_URL}/doctors')
    
    if response_patients.status_code == 200 and response_doctors.status_code == 200:
        patients = response_patients.json()['patients']
        doctors = response_doctors.json()['doctors']
        
        if patients and doctors:
            # Create appointment
            apt_date = datetime.now() + timedelta(days=5, hours=10)
            new_appointment = {
                'patient_id': patients[0]['id'],
                'doctor_id': doctors[0]['id'],
                'appointment_date': apt_date.isoformat(),
                'reason_for_visit': 'Test appointment',
                'duration_minutes': 30
            }
            response = requests.post(f'{BASE_URL}/appointments', json=new_appointment)
            print_result("Create New Appointment", response)
            
            if response.status_code == 201:
                apt_id = response.json()['appointment']['id']
                
                # Get appointment
                response = requests.get(f'{BASE_URL}/appointments/{apt_id}')
                print_result(f"Get Appointment {apt_id}", response)
                
                # Update appointment
                update_data = {'notes': 'Test notes updated'}
                response = requests.put(f'{BASE_URL}/appointments/{apt_id}', json=update_data)
                print_result(f"Update Appointment {apt_id}", response)
    
    # Test 6: Staff
    print("\n6. STAFF TESTS")
    print("-" * 60)
    
    response = requests.get(f'{BASE_URL}/staff')
    print_result("Get All Staff", response)
    
    # Create new staff
    new_staff = {
        'name': 'Test Staff Member',
        'email': f'test.staff.{datetime.now().timestamp()}@test.com',
        'position': 'Nurse',
        'department': 'Test Department',
        'employee_id': f'EMP-TEST-{int(datetime.now().timestamp())}'
    }
    response = requests.post(f'{BASE_URL}/staff', json=new_staff)
    print_result("Create New Staff", response)
    
    # Test 7: Error Handling
    print("\n7. ERROR HANDLING TESTS")
    print("-" * 60)
    
    response = requests.get(f'{BASE_URL}/patients/99999')
    print_result("Get Non-existent Patient (404)", response)
    
    response = requests.post(f'{BASE_URL}/patients', json={'phone': '555-1234'})
    print_result("Create Patient without required fields (400)", response)
    
    response = requests.get(f'{BASE_URL}/nonexistent')
    print_result("Access non-existent endpoint (404)", response)
    
    print("\n" + "="*60)
    print("API TESTS COMPLETED!")
    print("="*60 + "\n")

if __name__ == '__main__':
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("✗ ERROR: Cannot connect to the server!")
        print("Make sure the Flask application is running on http://localhost:5000")
    except Exception as e:
        print(f"✗ ERROR: {str(e)}")
