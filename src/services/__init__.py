"""
Services Package
SOLID Principles: Single Responsibility - Each service handles only its business logic
Open/Closed - Open for extension, closed for modification
"""

from .patient_service import PatientService
from .analytics_service import AnalyticsService
from .booking_service import BookingService

__all__ = ['PatientService', 'AnalyticsService', 'BookingService']
