"""
Models Package
SOLID Principles: Single Responsibility - Each model handles only its own data structure
"""

from .patient import Patient
from .doctor import Doctor
from .appointment import Appointment
from .medical_record import MedicalRecord
from .admin_request import AdminRequest

__all__ = ['Patient', 'Doctor', 'Appointment', 'MedicalRecord', 'AdminRequest']
