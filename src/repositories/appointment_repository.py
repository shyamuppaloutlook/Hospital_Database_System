"""
Appointment Repository
SOLID Principles: Single Responsibility - Handles only appointment data access
"""

from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session
from src.models.appointment import Appointment, AppointmentStatus
from src.config.database import db_config

class AppointmentRepository:
    """Appointment repository following Single Responsibility Principle"""
    
    def __init__(self):
        self.db = db_config
    
    def create(self, appointment_data: dict) -> Appointment:
        """Create a new appointment"""
        with self.db.get_session() as session:
            appointment = Appointment(**appointment_data)
            session.add(appointment)
            session.commit()
            session.refresh(appointment)
            return appointment
    
    def get_by_id(self, appointment_id: int) -> Optional[Appointment]:
        """Get appointment by ID"""
        with self.db.get_session() as session:
            return session.query(Appointment).filter(Appointment.id == appointment_id).first()
    
    def get_all(self) -> List[Appointment]:
        """Get all appointments"""
        with self.db.get_session() as session:
            return session.query(Appointment).all()
    
    def get_by_patient(self, patient_id: int) -> List[Appointment]:
        """Get appointments by patient"""
        with self.db.get_session() as session:
            return session.query(Appointment).filter(Appointment.patient_id == patient_id).all()
    
    def get_by_doctor(self, doctor_id: int) -> List[Appointment]:
        """Get appointments by doctor"""
        with self.db.get_session() as session:
            return session.query(Appointment).filter(Appointment.doctor_id == doctor_id).all()
    
    def get_by_date_range(self, start_date: datetime, end_date: datetime) -> List[Appointment]:
        """Get appointments within date range"""
        with self.db.get_session() as session:
            return session.query(Appointment).filter(
                Appointment.appointment_date.between(start_date, end_date)
            ).all()
    
    def update_status(self, appointment_id: int, status: AppointmentStatus) -> Optional[Appointment]:
        """Update appointment status"""
        with self.db.get_session() as session:
            appointment = session.query(Appointment).filter(Appointment.id == appointment_id).first()
            if appointment:
                appointment.status = status
                session.commit()
                session.refresh(appointment)
            return appointment
    
    def update(self, appointment_id: int, appointment_data: dict) -> Optional[Appointment]:
        """Update appointment"""
        with self.db.get_session() as session:
            appointment = session.query(Appointment).filter(Appointment.id == appointment_id).first()
            if appointment:
                for key, value in appointment_data.items():
                    setattr(appointment, key, value)
                session.commit()
                session.refresh(appointment)
            return appointment
    
    def delete(self, appointment_id: int) -> bool:
        """Delete appointment"""
        with self.db.get_session() as session:
            appointment = session.query(Appointment).filter(Appointment.id == appointment_id).first()
            if appointment:
                session.delete(appointment)
                session.commit()
                return True
            return False
    
    def check_availability(self, doctor_id: int, appointment_date: datetime) -> bool:
        """Check if doctor is available at given time"""
        with self.db.get_session() as session:
            existing = session.query(Appointment).filter(
                Appointment.doctor_id == doctor_id,
                Appointment.appointment_date == appointment_date,
                Appointment.status.in_([AppointmentStatus.SCHEDULED, AppointmentStatus.COMPLETED])
            ).first()
            return existing is None
