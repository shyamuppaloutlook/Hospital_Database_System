"""
Repositories Package
SOLID Principles: Single Responsibility - Each repository handles only its own data access
Dependency Inversion - Depends on abstractions, not concretions
"""

from .patient_repository import PatientRepository
from .doctor_repository import DoctorRepository
from .appointment_repository import AppointmentRepository
from .admin_request_repository import AdminRequestRepository

__all__ = ['PatientRepository', 'DoctorRepository', 'AppointmentRepository', 'AdminRequestRepository']
