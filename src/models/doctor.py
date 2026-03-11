"""
Doctor Model
SOLID Principles: Single Responsibility - Handles only doctor data structure
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from src.config.database import db_config

class Doctor(db_config.Base):
    """Doctor model following Single Responsibility Principle"""
    __tablename__ = 'doctors'
    
    id = Column(Integer, primary_key=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    specialization = Column(String(100), nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    phone = Column(String(20), nullable=False)
    license_number = Column(String(50), unique=True)
    years_experience = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    appointments = relationship("Appointment", back_populates="doctor")
    medical_records = relationship("MedicalRecord", back_populates="doctor")
    
    def __repr__(self):
        return f"<Doctor(id={self.id}, name='Dr. {self.first_name} {self.last_name}')>"
    
    @property
    def full_name(self):
        """Get doctor's full name with title"""
        return f"Dr. {self.first_name} {self.last_name}"
    
    def to_dict(self):
        """Convert doctor to dictionary"""
        return {
            'id': self.id,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'full_name': self.full_name,
            'specialization': self.specialization,
            'email': self.email,
            'phone': self.phone,
            'license_number': self.license_number,
            'years_experience': self.years_experience,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
