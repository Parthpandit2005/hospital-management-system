from flask import Flask, jsonify, render_template
from flask_cors import CORS
from config import config_by_name
from models import db
from routes_patients import patient_bp
from routes_doctors import doctor_bp
from routes_appointments import appointment_bp
from routes_departments import department_bp
from routes_staff import staff_bp
import os

def create_app(config_name='development'):
    """Application factory"""
    app = Flask(__name__, template_folder='templates', static_folder='static')
    
    # Load configuration
    config_class = config_by_name.get(config_name, config_by_name['default'])
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    CORS(app)
    
    # Register blueprints
    app.register_blueprint(patient_bp)
    app.register_blueprint(doctor_bp)
    app.register_blueprint(appointment_bp)
    app.register_blueprint(department_bp)
    app.register_blueprint(staff_bp)
    
    # Web UI route
    @app.route('/')
    def index():
        return render_template('index.html')
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Resource not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return jsonify({'error': 'Internal server error'}), 500
    
    # Health check endpoint
    @app.route('/api/health', methods=['GET'])
    def health_check():
        return jsonify({'status': 'Hospital Management System is running'}), 200
    
    # Statistics endpoint
    @app.route('/api/statistics', methods=['GET'])
    def get_statistics():
        try:
            from models import Patient, Doctor, Appointment, Department, Staff
            
            stats = {
                'total_patients': Patient.query.count(),
                'total_doctors': Doctor.query.count(),
                'total_appointments': Appointment.query.count(),
                'total_departments': Department.query.count(),
                'total_staff': Staff.query.count(),
                'active_patients': Patient.query.filter_by(is_active=True).count(),
                'available_doctors': Doctor.query.filter_by(is_available=True).count(),
                'scheduled_appointments': Appointment.query.filter_by(status='scheduled').count(),
                'completed_appointments': Appointment.query.filter_by(status='completed').count(),
                'cancelled_appointments': Appointment.query.filter_by(status='cancelled').count()
            }
            return jsonify(stats), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    # API documentation
    @app.route('/api', methods=['GET'])
    def api_docs():
        return jsonify({
            'Hospital Management System API': {
                'version': '1.0',
                'description': 'Complete backend system for hospital management',
                'endpoints': {
                    'Patients': '/api/patients',
                    'Doctors': '/api/doctors',
                    'Appointments': '/api/appointments',
                    'Departments': '/api/departments',
                    'Staff': '/api/staff',
                    'Health Check': '/api/health',
                    'Statistics': '/api/statistics'
                }
            }
        }), 200
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    return app

if __name__ == '__main__':
    app = create_app()
    print("Starting Hospital Management System...")
    app.run(debug=True, host='0.0.0.0', port=5000)
