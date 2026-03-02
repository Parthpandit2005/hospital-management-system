from flask import Blueprint, request, jsonify
from models import db, Department
from datetime import datetime

department_bp = Blueprint('departments', __name__, url_prefix='/api/departments')

# Create a new department
@department_bp.route('', methods=['POST'])
def create_department():
    try:
        data = request.get_json()
        
        if not data or not data.get('name'):
            return jsonify({'error': 'Department name is required'}), 400
        
        # Check if department already exists
        existing_department = Department.query.filter_by(name=data['name']).first()
        if existing_department:
            return jsonify({'error': 'Department with this name already exists'}), 409
        
        department = Department(
            name=data['name'],
            description=data.get('description'),
            head_of_department=data.get('head_of_department')
        )
        
        db.session.add(department)
        db.session.commit()
        
        return jsonify({'message': 'Department created successfully', 'department': department.to_dict()}), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Get all departments
@department_bp.route('', methods=['GET'])
def get_all_departments():
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        paginated_departments = Department.query.paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'departments': [dept.to_dict() for dept in paginated_departments.items],
            'total': paginated_departments.total,
            'pages': paginated_departments.pages,
            'current_page': page
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Get a specific department by ID
@department_bp.route('/<int:department_id>', methods=['GET'])
def get_department(department_id):
    try:
        department = Department.query.get(department_id)
        
        if not department:
            return jsonify({'error': 'Department not found'}), 404
        
        dept_data = department.to_dict()
        dept_data['doctors_count'] = len(department.doctors)
        dept_data['doctors'] = [doc.to_dict() for doc in department.doctors]
        
        return jsonify({'department': dept_data}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Update a department
@department_bp.route('/<int:department_id>', methods=['PUT'])
def update_department(department_id):
    try:
        department = Department.query.get(department_id)
        
        if not department:
            return jsonify({'error': 'Department not found'}), 404
        
        data = request.get_json()
        
        if data.get('name') and data['name'] != department.name:
            existing_department = Department.query.filter_by(name=data['name']).first()
            if existing_department:
                return jsonify({'error': 'Department with this name already exists'}), 409
            department.name = data['name']
        
        department.description = data.get('description', department.description)
        department.head_of_department = data.get('head_of_department', department.head_of_department)
        
        db.session.commit()
        
        return jsonify({'message': 'Department updated successfully', 'department': department.to_dict()}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Delete a department
@department_bp.route('/<int:department_id>', methods=['DELETE'])
def delete_department(department_id):
    try:
        department = Department.query.get(department_id)
        
        if not department:
            return jsonify({'error': 'Department not found'}), 404
        
        if department.doctors:
            return jsonify({'error': 'Cannot delete department with existing doctors'}), 409
        
        db.session.delete(department)
        db.session.commit()
        
        return jsonify({'message': 'Department deleted successfully'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
