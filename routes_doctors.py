from flask import Blueprint, request, jsonify
from models import db, Doctor, Department
from datetime import datetime

doctor_bp = Blueprint('doctors', __name__, url_prefix='/api/doctors')

# Create a new doctor
@doctor_bp.route('', methods=['POST'])
def create_doctor():
    try:
        data = request.get_json()
        
        required_fields = ['name', 'email', 'specialization', 'department_id', 'license_number']
        if not data or not all(data.get(field) for field in required_fields):
            return jsonify({'error': f'Required fields: {", ".join(required_fields)}'}), 400
        
        # Check if department exists
        department = Department.query.get(data['department_id'])
        if not department:
            return jsonify({'error': 'Department not found'}), 404
        
        # Check if doctor with email already exists
        existing_doctor = Doctor.query.filter_by(email=data['email']).first()
        if existing_doctor:
            return jsonify({'error': 'Doctor with this email already exists'}), 409
        
        # Check if license number already exists
        existing_license = Doctor.query.filter_by(license_number=data['license_number']).first()
        if existing_license:
            return jsonify({'error': 'Doctor with this license number already exists'}), 409
        
        doctor = Doctor(
            name=data['name'],
            email=data['email'],
            phone=data.get('phone'),
            specialization=data['specialization'],
            department_id=data['department_id'],
            license_number=data['license_number'],
            experience_years=data.get('experience_years'),
            is_available=data.get('is_available', True)
        )
        
        db.session.add(doctor)
        db.session.commit()
        
        return jsonify({'message': 'Doctor created successfully', 'doctor': doctor.to_dict()}), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Get all doctors
@doctor_bp.route('', methods=['GET'])
def get_all_doctors():
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        department_id = request.args.get('department_id', type=int)
        is_available = request.args.get('is_available', type=lambda x: x.lower() == 'true')
        
        query = Doctor.query
        
        if department_id:
            query = query.filter_by(department_id=department_id)
        
        if is_available is not None:
            query = query.filter_by(is_available=is_available)
        
        paginated_doctors = query.paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'doctors': [doctor.to_dict() for doctor in paginated_doctors.items],
            'total': paginated_doctors.total,
            'pages': paginated_doctors.pages,
            'current_page': page
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Get a specific doctor by ID
@doctor_bp.route('/<int:doctor_id>', methods=['GET'])
def get_doctor(doctor_id):
    try:
        doctor = Doctor.query.get(doctor_id)
        
        if not doctor:
            return jsonify({'error': 'Doctor not found'}), 404
        
        return jsonify({'doctor': doctor.to_dict()}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Update a doctor
@doctor_bp.route('/<int:doctor_id>', methods=['PUT'])
def update_doctor(doctor_id):
    try:
        doctor = Doctor.query.get(doctor_id)
        
        if not doctor:
            return jsonify({'error': 'Doctor not found'}), 404
        
        data = request.get_json()
        
        if data.get('email') and data['email'] != doctor.email:
            existing_doctor = Doctor.query.filter_by(email=data['email']).first()
            if existing_doctor:
                return jsonify({'error': 'Doctor with this email already exists'}), 409
        
        if data.get('department_id') and data['department_id'] != doctor.department_id:
            department = Department.query.get(data['department_id'])
            if not department:
                return jsonify({'error': 'Department not found'}), 404
            doctor.department_id = data['department_id']
        
        doctor.name = data.get('name', doctor.name)
        doctor.email = data.get('email', doctor.email)
        doctor.phone = data.get('phone', doctor.phone)
        doctor.specialization = data.get('specialization', doctor.specialization)
        doctor.experience_years = data.get('experience_years', doctor.experience_years)
        
        if data.get('is_available') is not None:
            doctor.is_available = data['is_available']
        
        db.session.commit()
        
        return jsonify({'message': 'Doctor updated successfully', 'doctor': doctor.to_dict()}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Delete a doctor
@doctor_bp.route('/<int:doctor_id>', methods=['DELETE'])
def delete_doctor(doctor_id):
    try:
        doctor = Doctor.query.get(doctor_id)
        
        if not doctor:
            return jsonify({'error': 'Doctor not found'}), 404
        
        db.session.delete(doctor)
        db.session.commit()
        
        return jsonify({'message': 'Doctor deleted successfully'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Get doctors by specialization
@doctor_bp.route('/specialization/<specialization>', methods=['GET'])
def get_doctors_by_specialization(specialization):
    try:
        doctors = Doctor.query.filter_by(specialization=specialization).all()
        
        return jsonify({'doctors': [doctor.to_dict() for doctor in doctors]}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Get available doctors
@doctor_bp.route('/available', methods=['GET'])
def get_available_doctors():
    try:
        doctors = Doctor.query.filter_by(is_available=True).all()
        
        return jsonify({'doctors': [doctor.to_dict() for doctor in doctors]}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
