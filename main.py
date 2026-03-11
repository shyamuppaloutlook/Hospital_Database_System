"""
Main Application Entry Point
SOLID Principles: Single Responsibility - Handles only application initialization
Dependency Inversion - Depends on abstractions
"""

from flask import Flask
from src.config.database import db_config
from src.controllers.main_controller import main_bp
from src.controllers.patient_controller import patient_bp
from src.controllers.analytics_controller import analytics_bp
import os

def create_app():
    """Application factory following Dependency Inversion Principle"""
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'hospital-secret-key-2024')
    
    # Initialize database
    db_config.initialize()
    
    # Register blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(patient_bp)
    app.register_blueprint(analytics_bp)
    
    # Create tables
    with app.app_context():
        db_config.create_tables()
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5001)
