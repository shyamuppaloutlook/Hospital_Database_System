"""
Patient Service
SOLID Principles: Single Responsibility - Handles only patient business logic
Open/Closed - Open for extension, closed for modification
"""

from typing import List, Dict, Optional
from src.repositories.patient_repository import PatientRepository
from src.models.patient import Patient
import re
from datetime import datetime

class PatientService:
    """Patient service following Single Responsibility Principle"""
    
    def __init__(self, patient_repo: PatientRepository):
        self.patient_repo = patient_repo
    
    def create_patient(self, patient_data: Dict) -> Patient:
        """Create a new patient with validation"""
        # Validate and clean data
        validated_data = self._validate_patient_data(patient_data)
        
        # Check for existing email
        existing_patient = self.patient_repo.get_by_email(validated_data['email'])
        if existing_patient:
            raise ValueError(f"Patient with email {validated_data['email']} already exists")
        
        return self.patient_repo.create(validated_data)
    
    def get_patient(self, patient_id: int) -> Optional[Patient]:
        """Get patient by ID"""
        return self.patient_repo.get_by_id(patient_id)
    
    def get_all_patients(self) -> List[Patient]:
        """Get all patients"""
        return self.patient_repo.get_all()
    
    def update_patient(self, patient_id: int, patient_data: Dict) -> Optional[Patient]:
        """Update patient with validation"""
        validated_data = self._validate_patient_data(patient_data, is_update=True)
        
        # Check email uniqueness if email is being updated
        if 'email' in validated_data:
            existing_patient = self.patient_repo.get_by_email(validated_data['email'])
            if existing_patient and existing_patient.id != patient_id:
                raise ValueError(f"Email {validated_data['email']} is already in use")
        
        return self.patient_repo.update(patient_id, validated_data)
    
    def delete_patient(self, patient_id: int) -> bool:
        """Delete patient"""
        return self.patient_repo.delete(patient_id)
    
    def search_patients(self, query: str) -> List[Patient]:
        """Search patients by name or email"""
        return self.patient_repo.search(query)
    
    def get_patient_statistics(self) -> Dict:
        """Get patient statistics"""
        return self.patient_repo.get_statistics()
    
    def _validate_patient_data(self, patient_data: Dict, is_update: bool = False) -> Dict:
        """Validate and clean patient data"""
        validated = {}
        
        # Required fields for creation
        required_fields = ['first_name', 'last_name', 'date_of_birth', 'email', 'phone']
        if not is_update:
            for field in required_fields:
                if field not in patient_data or not patient_data[field]:
                    raise ValueError(f"Field '{field}' is required")
        
        # Validate and clean name fields
        if 'first_name' in patient_data:
            first_name = patient_data['first_name'].strip().title()
            if len(first_name) < 2:
                raise ValueError("First name must be at least 2 characters")
            validated['first_name'] = first_name
        
        if 'last_name' in patient_data:
            last_name = patient_data['last_name'].strip().title()
            if len(last_name) < 2:
                raise ValueError("Last name must be at least 2 characters")
            validated['last_name'] = last_name
        
        # Validate email
        if 'email' in patient_data:
            email = patient_data['email'].strip().lower()
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(email_pattern, email):
                raise ValueError("Invalid email format")
            validated['email'] = email
        
        # Validate phone
        if 'phone' in patient_data:
            phone = re.sub(r'[-\s]', '', str(patient_data['phone']))
            if not phone.isdigit() or len(phone) != 10:
                raise ValueError("Phone number must be 10 digits")
            validated['phone'] = phone
        
        # Validate date of birth
        if 'date_of_birth' in patient_data:
            if isinstance(patient_data['date_of_birth'], str):
                try:
                    dob = datetime.strptime(patient_data['date_of_birth'], '%Y-%m-%d').date()
                except ValueError:
                    raise ValueError("Invalid date format. Use YYYY-MM-DD")
            else:
                dob = patient_data['date_of_birth']
            
            # Check reasonable age range
            today = datetime.now().date()
            age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
            if age < 0 or age > 120:
                raise ValueError("Invalid date of birth")
            
            validated['date_of_birth'] = dob
        
        # Validate blood type
        if 'blood_type' in patient_data and patient_data['blood_type']:
            valid_blood_types = ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']
            blood_type = patient_data['blood_type'].upper().strip()
            if blood_type not in valid_blood_types:
                raise ValueError(f"Invalid blood type. Must be one of: {', '.join(valid_blood_types)}")
            validated['blood_type'] = blood_type
        
        # Copy other fields
        optional_fields = ['address', 'emergency_contact', 'allergies']
        for field in optional_fields:
            if field in patient_data:
                validated[field] = patient_data[field].strip() if isinstance(patient_data[field], str) else patient_data[field]
        
        return validated
    
    def calculate_age(self, date_of_birth) -> int:
        """Calculate patient age"""
        today = datetime.now().date()
        return today.year - date_of_birth.year - ((today.month, today.day) < (date_of_birth.month, date_of_birth.day))
