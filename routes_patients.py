from flask import Blueprint, request, jsonify
from models import db, Patient
from datetime import datetime

patient_bp = Blueprint('patients', __name__, url_prefix='/api/patients')

# Create a new patient
@patient_bp.route('', methods=['POST'])
def create_patient():
    try:
        data = request.get_json()
        
        if not data or not data.get('name') or not data.get('phone'):
            return jsonify({'error': 'Name and phone are required'}), 400
        
        # Check if patient with email already exists
        if data.get('email'):
            existing_patient = Patient.query.filter_by(email=data['email']).first()
            if existing_patient:
                return jsonify({'error': 'Patient with this email already exists'}), 409
        
        patient = Patient(
            name=data['name'],
            email=data.get('email'),
            phone=data['phone'],
            date_of_birth=datetime.strptime(data['date_of_birth'], '%Y-%m-%d').date() if data.get('date_of_birth') else None,
            gender=data.get('gender'),
            address=data.get('address'),
            medical_history=data.get('medical_history'),
            blood_group=data.get('blood_group'),
            emergency_contact=data.get('emergency_contact'),
            emergency_contact_phone=data.get('emergency_contact_phone'),
            is_active=data.get('is_active', True)
        )
        
        db.session.add(patient)
        db.session.commit()
        
        return jsonify({'message': 'Patient created successfully', 'patient': patient.to_dict()}), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Get all patients
@patient_bp.route('', methods=['GET'])
def get_all_patients():
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        is_active = request.args.get('is_active', type=lambda x: x.lower() == 'true')
        
        query = Patient.query
        
        if is_active is not None:
            query = query.filter_by(is_active=is_active)
        
        paginated_patients = query.paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'patients': [patient.to_dict() for patient in paginated_patients.items],
            'total': paginated_patients.total,
            'pages': paginated_patients.pages,
            'current_page': page
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Get a specific patient by ID
@patient_bp.route('/<int:patient_id>', methods=['GET'])
def get_patient(patient_id):
    try:
        patient = Patient.query.get(patient_id)
        
        if not patient:
            return jsonify({'error': 'Patient not found'}), 404
        
        return jsonify({'patient': patient.to_dict()}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Update a patient
@patient_bp.route('/<int:patient_id>', methods=['PUT'])
def update_patient(patient_id):
    try:
        patient = Patient.query.get(patient_id)
        
        if not patient:
            return jsonify({'error': 'Patient not found'}), 404
        
        data = request.get_json()
        
        if data.get('email') and data['email'] != patient.email:
            existing_patient = Patient.query.filter_by(email=data['email']).first()
            if existing_patient:
                return jsonify({'error': 'Patient with this email already exists'}), 409
        
        patient.name = data.get('name', patient.name)
        patient.email = data.get('email', patient.email)
        patient.phone = data.get('phone', patient.phone)
        patient.gender = data.get('gender', patient.gender)
        patient.address = data.get('address', patient.address)
        patient.medical_history = data.get('medical_history', patient.medical_history)
        patient.blood_group = data.get('blood_group', patient.blood_group)
        patient.emergency_contact = data.get('emergency_contact', patient.emergency_contact)
        patient.emergency_contact_phone = data.get('emergency_contact_phone', patient.emergency_contact_phone)
        
        if data.get('is_active') is not None:
            patient.is_active = data['is_active']
        
        if data.get('date_of_birth'):
            patient.date_of_birth = datetime.strptime(data['date_of_birth'], '%Y-%m-%d').date()
        
        db.session.commit()
        
        return jsonify({'message': 'Patient updated successfully', 'patient': patient.to_dict()}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Delete a patient
@patient_bp.route('/<int:patient_id>', methods=['DELETE'])
def delete_patient(patient_id):
    try:
        patient = Patient.query.get(patient_id)
        
        if not patient:
            return jsonify({'error': 'Patient not found'}), 404
        
        db.session.delete(patient)
        db.session.commit()
        
        return jsonify({'message': 'Patient deleted successfully'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Search patients
@patient_bp.route('/search', methods=['GET'])
def search_patients():
    try:
        query_str = request.args.get('query', '').lower()
        
        if not query_str:
            return jsonify({'error': 'Query parameter is required'}), 400
        
        patients = Patient.query.filter(
            (Patient.name.ilike(f'%{query_str}%')) |
            (Patient.email.ilike(f'%{query_str}%')) |
            (Patient.phone.contains(query_str))
        ).all()
        
        return jsonify({'patients': [patient.to_dict() for patient in patients]}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
