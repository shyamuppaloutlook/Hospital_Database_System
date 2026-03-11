"""
Admin Request Model
SOLID Principles: Single Responsibility - Handles only admin request data structure
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from src.config.database import db_config
import enum

class RequestType(enum.Enum):
    BOOKING_CHANGE = 'booking_change'
    RECORD_ACCESS = 'record_access'
    INSURANCE_CLAIM = 'insurance_claim'
    REFERRAL = 'referral'
    PRESCRIPTION_RENEWAL = 'prescription_renewal'
    OTHER = 'other'

class RequestStatus(enum.Enum):
    PENDING = 'pending'
    APPROVED = 'approved'
    REJECTED = 'rejected'
    PROCESSING = 'processing'

class AdminRequest(db_config.Base):
    """Admin request model following Single Responsibility Principle"""
    __tablename__ = 'admin_requests'
    
    id = Column(Integer, primary_key=True)
    request_type = Column(Enum(RequestType), nullable=False)
    status = Column(Enum(RequestStatus), default=RequestStatus.PENDING)
    patient_id = Column(Integer, ForeignKey('patients.id'))
    details = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    processed_at = Column(DateTime)
    processed_by = Column(Integer, ForeignKey('doctors.id'))
    
    # Relationships
    patient = relationship("Patient", back_populates="admin_requests")
    processor = relationship("Doctor", foreign_keys=[processed_by])
    
    def __repr__(self):
        return f"<AdminRequest(id={self.id}, type={self.request_type.value}, status={self.status.value})>"
    
    @property
    def request_type_display(self):
        """Get display-friendly request type"""
        return self.request_type.value.replace('_', ' ').title()
    
    @property
    def status_display(self):
        """Get display-friendly status"""
        return self.status.value.title()
    
    def to_dict(self):
        """Convert admin request to dictionary"""
        return {
            'id': self.id,
            'request_type': self.request_type.value,
            'request_type_display': self.request_type_display,
            'status': self.status.value,
            'status_display': self.status_display,
            'patient_id': self.patient_id,
            'details': self.details,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'processed_at': self.processed_at.isoformat() if self.processed_at else None,
            'processed_by': self.processed_by,
            'patient_name': self.patient.full_name if self.patient else None,
            'processor_name': self.processor.full_name if self.processor else None
        }
