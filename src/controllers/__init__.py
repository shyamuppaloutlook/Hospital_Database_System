"""
Controllers Package
SOLID Principles: Single Responsibility - Each controller handles only its own HTTP logic
"""

from .main_controller import MainController
from .patient_controller import PatientController
from .analytics_controller import AnalyticsController

__all__ = ['MainController', 'PatientController', 'AnalyticsController']
