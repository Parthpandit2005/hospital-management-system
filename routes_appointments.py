from flask import Blueprint, request, jsonify
from models import db, Appointment, Patient, Doctor, AppointmentStatus
from datetime import datetime

appointment_bp = Blueprint('appointments', __name__, url_prefix='/api/appointments')

# Create a new appointment
@appointment_bp.route('', methods=['POST'])
def create_appointment():
    try:
        data = request.get_json()
        
        required_fields = ['patient_id', 'doctor_id', 'appointment_date']
        if not data or not all(data.get(field) for field in required_fields):
            return jsonify({'error': f'Required fields: {", ".join(required_fields)}'}), 400
        
        # Check if patient exists
        patient = Patient.query.get(data['patient_id'])
        if not patient:
            return jsonify({'error': 'Patient not found'}), 404
        
        # Check if doctor exists
        doctor = Doctor.query.get(data['doctor_id'])
        if not doctor:
            return jsonify({'error': 'Doctor not found'}), 404
        
        # Parse appointment date
        try:
            appointment_date = datetime.fromisoformat(data['appointment_date'].replace('Z', '+00:00'))
        except:
            try:
                appointment_date = datetime.strptime(data['appointment_date'], '%Y-%m-%d %H:%M:%S')
            except:
                return jsonify({'error': 'Invalid appointment date format'}), 400
        
        appointment = Appointment(
            patient_id=data['patient_id'],
            doctor_id=data['doctor_id'],
            appointment_date=appointment_date,
            duration_minutes=data.get('duration_minutes', 30),
            reason_for_visit=data.get('reason_for_visit'),
            status=data.get('status', AppointmentStatus.SCHEDULED.value),
            notes=data.get('notes')
        )
        
        db.session.add(appointment)
        db.session.commit()
        
        return jsonify({'message': 'Appointment created successfully', 'appointment': appointment.to_dict()}), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Get all appointments
@appointment_bp.route('', methods=['GET'])
def get_all_appointments():
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        patient_id = request.args.get('patient_id', type=int)
        doctor_id = request.args.get('doctor_id', type=int)
        status = request.args.get('status')
        
        query = Appointment.query
        
        if patient_id:
            query = query.filter_by(patient_id=patient_id)
        
        if doctor_id:
            query = query.filter_by(doctor_id=doctor_id)
        
        if status:
            query = query.filter_by(status=status)
        
        # Order by appointment date
        query = query.order_by(Appointment.appointment_date.desc())
        
        paginated_appointments = query.paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'appointments': [apt.to_dict() for apt in paginated_appointments.items],
            'total': paginated_appointments.total,
            'pages': paginated_appointments.pages,
            'current_page': page
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Get a specific appointment by ID
@appointment_bp.route('/<int:appointment_id>', methods=['GET'])
def get_appointment(appointment_id):
    try:
        appointment = Appointment.query.get(appointment_id)
        
        if not appointment:
            return jsonify({'error': 'Appointment not found'}), 404
        
        return jsonify({'appointment': appointment.to_dict()}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Update an appointment
@appointment_bp.route('/<int:appointment_id>', methods=['PUT'])
def update_appointment(appointment_id):
    try:
        appointment = Appointment.query.get(appointment_id)
        
        if not appointment:
            return jsonify({'error': 'Appointment not found'}), 404
        
        data = request.get_json()
        
        appointment.reason_for_visit = data.get('reason_for_visit', appointment.reason_for_visit)
        appointment.status = data.get('status', appointment.status)
        appointment.notes = data.get('notes', appointment.notes)
        appointment.prescription = data.get('prescription', appointment.prescription)
        appointment.diagnosis = data.get('diagnosis', appointment.diagnosis)
        appointment.duration_minutes = data.get('duration_minutes', appointment.duration_minutes)
        
        db.session.commit()
        
        return jsonify({'message': 'Appointment updated successfully', 'appointment': appointment.to_dict()}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Cancel an appointment
@appointment_bp.route('/<int:appointment_id>/cancel', methods=['PUT'])
def cancel_appointment(appointment_id):
    try:
        appointment = Appointment.query.get(appointment_id)
        
        if not appointment:
            return jsonify({'error': 'Appointment not found'}), 404
        
        appointment.status = AppointmentStatus.CANCELLED.value
        db.session.commit()
        
        return jsonify({'message': 'Appointment cancelled successfully', 'appointment': appointment.to_dict()}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Complete an appointment
@appointment_bp.route('/<int:appointment_id>/complete', methods=['PUT'])
def complete_appointment(appointment_id):
    try:
        appointment = Appointment.query.get(appointment_id)
        
        if not appointment:
            return jsonify({'error': 'Appointment not found'}), 404
        
        data = request.get_json() or {}
        
        appointment.status = AppointmentStatus.COMPLETED.value
        appointment.diagnosis = data.get('diagnosis', appointment.diagnosis)
        appointment.prescription = data.get('prescription', appointment.prescription)
        appointment.notes = data.get('notes', appointment.notes)
        
        db.session.commit()
        
        return jsonify({'message': 'Appointment completed successfully', 'appointment': appointment.to_dict()}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Delete an appointment
@appointment_bp.route('/<int:appointment_id>', methods=['DELETE'])
def delete_appointment(appointment_id):
    try:
        appointment = Appointment.query.get(appointment_id)
        
        if not appointment:
            return jsonify({'error': 'Appointment not found'}), 404
        
        db.session.delete(appointment)
        db.session.commit()
        
        return jsonify({'message': 'Appointment deleted successfully'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Get upcoming appointments
@appointment_bp.route('/upcoming', methods=['GET'])
def get_upcoming_appointments():
    try:
        doctor_id = request.args.get('doctor_id', type=int)
        patient_id = request.args.get('patient_id', type=int)
        
        query = Appointment.query.filter(
            Appointment.status == AppointmentStatus.SCHEDULED.value,
            Appointment.appointment_date >= datetime.utcnow()
        ).order_by(Appointment.appointment_date.asc())
        
        if doctor_id:
            query = query.filter_by(doctor_id=doctor_id)
        
        if patient_id:
            query = query.filter_by(patient_id=patient_id)
        
        appointments = query.all()
        
        return jsonify({'appointments': [apt.to_dict() for apt in appointments]}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
