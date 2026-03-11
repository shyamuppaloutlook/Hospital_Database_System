"""
Doctor Repository
SOLID Principles: Single Responsibility - Handles only doctor data access
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from src.models.doctor import Doctor
from src.config.database import db_config

class DoctorRepository:
    """Doctor repository following Single Responsibility Principle"""
    
    def __init__(self):
        self.db = db_config
    
    def create(self, doctor_data: dict) -> Doctor:
        """Create a new doctor"""
        with self.db.get_session() as session:
            doctor = Doctor(**doctor_data)
            session.add(doctor)
            session.commit()
            session.refresh(doctor)
            return doctor
    
    def get_by_id(self, doctor_id: int) -> Optional[Doctor]:
        """Get doctor by ID"""
        with self.db.get_session() as session:
            return session.query(Doctor).filter(Doctor.id == doctor_id).first()
    
    def get_all(self) -> List[Doctor]:
        """Get all doctors"""
        with self.db.get_session() as session:
            return session.query(Doctor).all()
    
    def get_by_specialization(self, specialization: str) -> List[Doctor]:
        """Get doctors by specialization"""
        with self.db.get_session() as session:
            return session.query(Doctor).filter(Doctor.specialization.ilike(f'%{specialization}%')).all()
    
    def update(self, doctor_id: int, doctor_data: dict) -> Optional[Doctor]:
        """Update doctor"""
        with self.db.get_session() as session:
            doctor = session.query(Doctor).filter(Doctor.id == doctor_id).first()
            if doctor:
                for key, value in doctor_data.items():
                    setattr(doctor, key, value)
                session.commit()
                session.refresh(doctor)
            return doctor
    
    def delete(self, doctor_id: int) -> bool:
        """Delete doctor"""
        with self.db.get_session() as session:
            doctor = session.query(Doctor).filter(Doctor.id == doctor_id).first()
            if doctor:
                session.delete(doctor)
                session.commit()
                return True
            return False
