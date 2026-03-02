from flask import Blueprint, request, jsonify
from models import db, Staff
from datetime import datetime

staff_bp = Blueprint('staff', __name__, url_prefix='/api/staff')

# Create a new staff member
@staff_bp.route('', methods=['POST'])
def create_staff():
    try:
        data = request.get_json()
        
        required_fields = ['name', 'email', 'position', 'employee_id']
        if not data or not all(data.get(field) for field in required_fields):
            return jsonify({'error': f'Required fields: {", ".join(required_fields)}'}), 400
        
        # Check if email already exists
        existing_staff = Staff.query.filter_by(email=data['email']).first()
        if existing_staff:
            return jsonify({'error': 'Staff with this email already exists'}), 409
        
        # Check if employee_id already exists
        existing_id = Staff.query.filter_by(employee_id=data['employee_id']).first()
        if existing_id:
            return jsonify({'error': 'Staff with this employee ID already exists'}), 409
        
        staff = Staff(
            name=data['name'],
            email=data['email'],
            phone=data.get('phone'),
            position=data['position'],
            department=data.get('department'),
            employee_id=data['employee_id'],
            date_of_joining=datetime.strptime(data['date_of_joining'], '%Y-%m-%d').date() if data.get('date_of_joining') else None,
            salary=data.get('salary'),
            is_active=data.get('is_active', True)
        )
        
        db.session.add(staff)
        db.session.commit()
        
        return jsonify({'message': 'Staff created successfully', 'staff': staff.to_dict()}), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Get all staff
@staff_bp.route('', methods=['GET'])
def get_all_staff():
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        department = request.args.get('department')
        position = request.args.get('position')
        is_active = request.args.get('is_active', type=lambda x: x.lower() == 'true')
        
        query = Staff.query
        
        if department:
            query = query.filter_by(department=department)
        
        if position:
            query = query.filter_by(position=position)
        
        if is_active is not None:
            query = query.filter_by(is_active=is_active)
        
        paginated_staff = query.paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'staff': [member.to_dict() for member in paginated_staff.items],
            'total': paginated_staff.total,
            'pages': paginated_staff.pages,
            'current_page': page
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Get a specific staff member by ID
@staff_bp.route('/<int:staff_id>', methods=['GET'])
def get_staff(staff_id):
    try:
        staff = Staff.query.get(staff_id)
        
        if not staff:
            return jsonify({'error': 'Staff not found'}), 404
        
        return jsonify({'staff': staff.to_dict()}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Update a staff member
@staff_bp.route('/<int:staff_id>', methods=['PUT'])
def update_staff(staff_id):
    try:
        staff = Staff.query.get(staff_id)
        
        if not staff:
            return jsonify({'error': 'Staff not found'}), 404
        
        data = request.get_json()
        
        if data.get('email') and data['email'] != staff.email:
            existing_staff = Staff.query.filter_by(email=data['email']).first()
            if existing_staff:
                return jsonify({'error': 'Staff with this email already exists'}), 409
        
        staff.name = data.get('name', staff.name)
        staff.email = data.get('email', staff.email)
        staff.phone = data.get('phone', staff.phone)
        staff.position = data.get('position', staff.position)
        staff.department = data.get('department', staff.department)
        staff.salary = data.get('salary', staff.salary)
        
        if data.get('is_active') is not None:
            staff.is_active = data['is_active']
        
        db.session.commit()
        
        return jsonify({'message': 'Staff updated successfully', 'staff': staff.to_dict()}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Delete a staff member
@staff_bp.route('/<int:staff_id>', methods=['DELETE'])
def delete_staff(staff_id):
    try:
        staff = Staff.query.get(staff_id)
        
        if not staff:
            return jsonify({'error': 'Staff not found'}), 404
        
        db.session.delete(staff)
        db.session.commit()
        
        return jsonify({'message': 'Staff deleted successfully'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Get staff by department
@staff_bp.route('/department/<department_name>', methods=['GET'])
def get_staff_by_department(department_name):
    try:
        staff_members = Staff.query.filter_by(department=department_name).all()
        
        return jsonify({'staff': [member.to_dict() for member in staff_members]}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
