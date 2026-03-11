"""
Patient Controller
SOLID Principles: Single Responsibility - Handles only patient HTTP requests
"""

from flask import Blueprint, request, jsonify, render_template, flash, redirect, url_for
from src.services.patient_service import PatientService
from src.repositories.patient_repository import PatientRepository

patient_bp = Blueprint('patient', __name__, url_prefix='/patients')

class PatientController:
    """Patient controller following Single Responsibility Principle"""
    
    def __init__(self):
        self.patient_repo = PatientRepository()
        self.patient_service = PatientService(self.patient_repo)
    
    @patient_bp.route('/')
    def patients():
        """Patients list page"""
        controller = PatientController()
        patients = controller.patient_service.get_all_patients()
        return render_template('patients.html', patients=patients)
    
    @patient_bp.route('/api/patients', methods=['POST'])
    def create_patient():
        """Create new patient API endpoint"""
        try:
            controller = PatientController()
            patient_data = request.get_json()
            
            patient = controller.patient_service.create_patient(patient_data)
            
            return jsonify({
                'success': True,
                'patient': patient.to_dict()
            }), 201
            
        except ValueError as e:
            return jsonify({
                'success': False,
                'error': str(e)
            }), 400
        except Exception as e:
            return jsonify({
                'success': False,
                'error': 'Internal server error'
            }), 500
    
    @patient_bp.route('/api/patients/<int:patient_id>', methods=['GET'])
    def get_patient(patient_id):
        """Get patient by ID API endpoint"""
        try:
            controller = PatientController()
            patient = controller.patient_service.get_patient(patient_id)
            
            if not patient:
                return jsonify({
                    'success': False,
                    'error': 'Patient not found'
                }), 404
            
            return jsonify({
                'success': True,
                'patient': patient.to_dict()
            })
            
        except Exception as e:
            return jsonify({
                'success': False,
                'error': 'Internal server error'
            }), 500
    
    @patient_bp.route('/api/patients/<int:patient_id>', methods=['PUT'])
    def update_patient(patient_id):
        """Update patient API endpoint"""
        try:
            controller = PatientController()
            patient_data = request.get_json()
            
            patient = controller.patient_service.update_patient(patient_id, patient_data)
            
            if not patient:
                return jsonify({
                    'success': False,
                    'error': 'Patient not found'
                }), 404
            
            return jsonify({
                'success': True,
                'patient': patient.to_dict()
            })
            
        except ValueError as e:
            return jsonify({
                'success': False,
                'error': str(e)
            }), 400
        except Exception as e:
            return jsonify({
                'success': False,
                'error': 'Internal server error'
            }), 500
    
    @patient_bp.route('/api/patients/<int:patient_id>', methods=['DELETE'])
    def delete_patient(patient_id):
        """Delete patient API endpoint"""
        try:
            controller = PatientController()
            success = controller.patient_service.delete_patient(patient_id)
            
            if not success:
                return jsonify({
                    'success': False,
                    'error': 'Patient not found'
                }), 404
            
            return jsonify({
                'success': True,
                'message': 'Patient deleted successfully'
            })
            
        except Exception as e:
            return jsonify({
                'success': False,
                'error': 'Internal server error'
            }), 500
    
    @patient_bp.route('/api/patients/search')
    def search_patients():
        """Search patients API endpoint"""
        try:
            controller = PatientController()
            query = request.args.get('q', '')
            
            patients = controller.patient_service.search_patients(query)
            
            return jsonify({
                'success': True,
                'patients': [patient.to_dict() for patient in patients]
            })
            
        except Exception as e:
            return jsonify({
                'success': False,
                'error': 'Internal server error'
            }), 500
    
    @patient_bp.route('/api/patients/export')
    def export_patients():
        """Export patients API endpoint"""
        try:
            controller = PatientController()
            patients = controller.patient_service.get_all_patients()
            
            # Convert to CSV format
            import csv
            import io
            
            output = io.StringIO()
            writer = csv.writer(output)
            
            # Write header
            writer.writerow(['ID', 'First Name', 'Last Name', 'Email', 'Phone', 'Blood Type', 'Age'])
            
            # Write data
            for patient in patients:
                writer.writerow([
                    patient.id,
                    patient.first_name,
                    patient.last_name,
                    patient.email,
                    patient.phone,
                    patient.blood_type or '',
                    patient.age
                ])
            
            output.seek(0)
            
            from flask import Response
            return Response(
                output.getvalue(),
                mimetype='text/csv',
                headers={'Content-Disposition': 'attachment; filename=patients.csv'}
            )
            
        except Exception as e:
            return jsonify({
                'success': False,
                'error': 'Internal server error'
            }), 500
