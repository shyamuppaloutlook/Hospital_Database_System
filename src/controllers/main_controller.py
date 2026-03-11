"""
Main Controller
SOLID Principles: Single Responsibility - Handles only main HTTP requests
"""

from flask import Blueprint, render_template, jsonify
from src.services.analytics_service import AnalyticsService
from src.repositories.patient_repository import PatientRepository
from src.repositories.appointment_repository import AppointmentRepository

main_bp = Blueprint('main', __name__)

class MainController:
    """Main controller following Single Responsibility Principle"""
    
    def __init__(self):
        self.patient_repo = PatientRepository()
        self.appointment_repo = AppointmentRepository()
        self.analytics_service = AnalyticsService(self.patient_repo, self.appointment_repo)
    
    @main_bp.route('/')
    def dashboard():
        """Main dashboard page"""
        controller = MainController()
        
        # Get basic statistics
        patients = controller.patient_repo.get_all()
        appointments = controller.appointment_repo.get_all()
        
        stats = {
            'total_patients': len(patients),
            'total_appointments': len(appointments),
            'recent_appointments': appointments[:5] if appointments else []
        }
        
        return render_template('dashboard.html', **stats)
    
    @main_bp.route('/analytics')
    def analytics():
        """Analytics dashboard page"""
        controller = MainController()
        
        # Generate analytics data
        dashboard_data = controller.analytics_service.generate_dashboard_data()
        
        return render_template('analytics.html', **dashboard_data)
    
    @main_bp.route('/api/health')
    def health_check():
        """Health check endpoint"""
        return jsonify({
            'status': 'healthy',
            'message': 'Hospital Management System is running',
            'version': '1.0.0'
        })
