"""
Analytics Controller
SOLID Principles: Single Responsibility - Handles only analytics HTTP requests
"""

from flask import Blueprint, jsonify, render_template
from src.services.analytics_service import AnalyticsService
from src.repositories.patient_repository import PatientRepository
from src.repositories.appointment_repository import AppointmentRepository

analytics_bp = Blueprint('analytics', __name__, url_prefix='/analytics')

class AnalyticsController:
    """Analytics controller following Single Responsibility Principle"""
    
    def __init__(self):
        self.patient_repo = PatientRepository()
        self.appointment_repo = AppointmentRepository()
        self.analytics_service = AnalyticsService(self.patient_repo, self.appointment_repo)
    
    @analytics_bp.route('/')
    def analytics_dashboard():
        """Analytics dashboard page"""
        controller = AnalyticsController()
        
        # Generate analytics data
        dashboard_data = controller.analytics_service.generate_dashboard_data()
        
        return render_template('analytics.html', **dashboard_data)
    
    @analytics_bp.route('/api/dashboard')
    def get_dashboard_data():
        """Get dashboard data API endpoint"""
        try:
            controller = AnalyticsController()
            dashboard_data = controller.analytics_service.generate_dashboard_data()
            
            return jsonify({
                'success': True,
                'data': dashboard_data
            })
            
        except Exception as e:
            return jsonify({
                'success': False,
                'error': 'Internal server error'
            }), 500
    
    @analytics_bp.route('/api/patient-demographics')
    def get_patient_demographics():
        """Get patient demographics API endpoint"""
        try:
            controller = AnalyticsController()
            patients = controller.patient_repo.get_all()
            
            # Convert to DataFrame for analysis
            import pandas as pd
            patient_data = [patient.to_dict() for patient in patients]
            patients_df = pd.DataFrame(patient_data)
            
            demographics = controller.analytics_service._analyze_patient_demographics(patients_df)
            
            return jsonify({
                'success': True,
                'demographics': demographics
            })
            
        except Exception as e:
            return jsonify({
                'success': False,
                'error': 'Internal server error'
            }), 500
    
    @analytics_bp.route('/api/appointment-patterns')
    def get_appointment_patterns():
        """Get appointment patterns API endpoint"""
        try:
            controller = AnalyticsController()
            appointments = controller.appointment_repo.get_all()
            
            # Convert to DataFrame for analysis
            import pandas as pd
            appointment_data = [apt.to_dict() for apt in appointments]
            appointments_df = pd.DataFrame(appointment_data)
            
            patterns = controller.analytics_service._analyze_appointment_patterns(appointments_df)
            
            return jsonify({
                'success': True,
                'patterns': patterns
            })
            
        except Exception as e:
            return jsonify({
                'success': False,
                'error': 'Internal server error'
            }), 500
    
    @analytics_bp.route('/api/visualizations')
    def get_visualizations():
        """Get visualizations API endpoint"""
        try:
            controller = AnalyticsController()
            
            # Get data
            patients = controller.patient_repo.get_all()
            appointments = controller.appointment_repo.get_all()
            
            # Convert to DataFrames
            import pandas as pd
            patient_data = [patient.to_dict() for patient in patients]
            appointment_data = [apt.to_dict() for apt in appointments]
            
            patients_df = pd.DataFrame(patient_data)
            appointments_df = pd.DataFrame(appointment_data)
            
            # Create visualizations
            visualizations = controller.analytics_service._create_visualizations(patients_df, appointments_df)
            
            return jsonify({
                'success': True,
                'visualizations': visualizations
            })
            
        except Exception as e:
            return jsonify({
                'success': False,
                'error': 'Internal server error'
            }), 500
    
    @analytics_bp.route('/api/metrics')
    def get_metrics():
        """Get key performance metrics API endpoint"""
        try:
            controller = AnalyticsController()
            
            # Get data
            patients = controller.patient_repo.get_all()
            appointments = controller.appointment_repo.get_all()
            
            # Convert to DataFrames
            import pandas as pd
            patient_data = [patient.to_dict() for patient in patients]
            appointment_data = [apt.to_dict() for apt in appointments]
            
            patients_df = pd.DataFrame(patient_data)
            appointments_df = pd.DataFrame(appointment_data)
            
            # Calculate metrics
            metrics = controller.analytics_service._calculate_metrics(patients_df, appointments_df)
            
            return jsonify({
                'success': True,
                'metrics': metrics
            })
            
        except Exception as e:
            return jsonify({
                'success': False,
                'error': 'Internal server error'
            }), 500
