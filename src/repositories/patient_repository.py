"""
Patient Repository
SOLID Principles: Single Responsibility - Handles only patient data access
Dependency Inversion - Depends on abstractions
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from src.models.patient import Patient
from src.config.database import db_config

class IPatientRepository:
    """Interface for patient repository following Dependency Inversion Principle"""
    
    def create(self, patient_data: dict) -> Patient:
        pass
    
    def get_by_id(self, patient_id: int) -> Optional[Patient]:
        pass
    
    def get_all(self) -> List[Patient]:
        pass
    
    def get_by_email(self, email: str) -> Optional[Patient]:
        pass
    
    def update(self, patient_id: int, patient_data: dict) -> Optional[Patient]:
        pass
    
    def delete(self, patient_id: int) -> bool:
        pass
    
    def search(self, query: str) -> List[Patient]:
        pass

class PatientRepository(IPatientRepository):
    """Concrete implementation of patient repository"""
    
    def __init__(self):
        self.db = db_config
    
    def create(self, patient_data: dict) -> Patient:
        """Create a new patient"""
        with self.db.get_session() as session:
            patient = Patient(**patient_data)
            session.add(patient)
            session.commit()
            session.refresh(patient)
            return patient
    
    def get_by_id(self, patient_id: int) -> Optional[Patient]:
        """Get patient by ID"""
        with self.db.get_session() as session:
            return session.query(Patient).filter(Patient.id == patient_id).first()
    
    def get_all(self) -> List[Patient]:
        """Get all patients"""
        with self.db.get_session() as session:
            return session.query(Patient).all()
    
    def get_by_email(self, email: str) -> Optional[Patient]:
        """Get patient by email"""
        with self.db.get_session() as session:
            return session.query(Patient).filter(Patient.email == email).first()
    
    def update(self, patient_id: int, patient_data: dict) -> Optional[Patient]:
        """Update patient"""
        with self.db.get_session() as session:
            patient = session.query(Patient).filter(Patient.id == patient_id).first()
            if patient:
                for key, value in patient_data.items():
                    setattr(patient, key, value)
                session.commit()
                session.refresh(patient)
            return patient
    
    def delete(self, patient_id: int) -> bool:
        """Delete patient"""
        with self.db.get_session() as session:
            patient = session.query(Patient).filter(Patient.id == patient_id).first()
            if patient:
                session.delete(patient)
                session.commit()
                return True
            return False
    
    def search(self, query: str) -> List[Patient]:
        """Search patients by name or email"""
        with self.db.get_session() as session:
            return session.query(Patient).filter(
                (Patient.first_name.ilike(f'%{query}%')) |
                (Patient.last_name.ilike(f'%{query}%')) |
                (Patient.email.ilike(f'%{query}%'))
            ).all()
    
    def get_statistics(self) -> dict:
        """Get patient statistics"""
        with self.db.get_session() as session:
            total_patients = session.query(Patient).count()
            
            # Blood type distribution
            blood_types = session.query(Patient.blood_type, session.query(Patient).filter(Patient.blood_type == Patient.blood_type).count()).filter(Patient.blood_type.isnot(None)).all()
            
            return {
                'total_patients': total_patients,
                'blood_type_distribution': dict(blood_types)
            }
