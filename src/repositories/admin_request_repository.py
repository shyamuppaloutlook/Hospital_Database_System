"""
Admin Request Repository
SOLID Principles: Single Responsibility - Handles only admin request data access
"""

from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session
from src.models.admin_request import AdminRequest, RequestStatus, RequestType
from src.config.database import db_config

class AdminRequestRepository:
    """Admin request repository following Single Responsibility Principle"""
    
    def __init__(self):
        self.db = db_config
    
    def create(self, request_data: dict) -> AdminRequest:
        """Create a new admin request"""
        with self.db.get_session() as session:
            request = AdminRequest(**request_data)
            session.add(request)
            session.commit()
            session.refresh(request)
            return request
    
    def get_by_id(self, request_id: int) -> Optional[AdminRequest]:
        """Get admin request by ID"""
        with self.db.get_session() as session:
            return session.query(AdminRequest).filter(AdminRequest.id == request_id).first()
    
    def get_all(self) -> List[AdminRequest]:
        """Get all admin requests"""
        with self.db.get_session() as session:
            return session.query(AdminRequest).order_by(AdminRequest.created_at.desc()).all()
    
    def get_by_status(self, status: RequestStatus) -> List[AdminRequest]:
        """Get admin requests by status"""
        with self.db.get_session() as session:
            return session.query(AdminRequest).filter(AdminRequest.status == status).all()
    
    def get_by_patient(self, patient_id: int) -> List[AdminRequest]:
        """Get admin requests by patient"""
        with self.db.get_session() as session:
            return session.query(AdminRequest).filter(AdminRequest.patient_id == patient_id).all()
    
    def get_by_type(self, request_type: RequestType) -> List[AdminRequest]:
        """Get admin requests by type"""
        with self.db.get_session() as session:
            return session.query(AdminRequest).filter(AdminRequest.request_type == request_type).all()
    
    def update_status(self, request_id: int, status: RequestStatus, processed_by: int = None) -> Optional[AdminRequest]:
        """Update admin request status"""
        with self.db.get_session() as session:
            request = session.query(AdminRequest).filter(AdminRequest.id == request_id).first()
            if request:
                request.status = status
                request.processed_at = datetime.utcnow()
                if processed_by:
                    request.processed_by = processed_by
                session.commit()
                session.refresh(request)
            return request
    
    def update(self, request_id: int, request_data: dict) -> Optional[AdminRequest]:
        """Update admin request"""
        with self.db.get_session() as session:
            request = session.query(AdminRequest).filter(AdminRequest.id == request_id).first()
            if request:
                for key, value in request_data.items():
                    setattr(request, key, value)
                session.commit()
                session.refresh(request)
            return request
    
    def delete(self, request_id: int) -> bool:
        """Delete admin request"""
        with self.db.get_session() as session:
            request = session.query(AdminRequest).filter(AdminRequest.id == request_id).first()
            if request:
                session.delete(request)
                session.commit()
                return True
            return False
    
    def get_statistics(self) -> dict:
        """Get admin request statistics"""
        with self.db.get_session() as session:
            total = session.query(AdminRequest).count()
            pending = session.query(AdminRequest).filter(AdminRequest.status == RequestStatus.PENDING).count()
            approved = session.query(AdminRequest).filter(AdminRequest.status == RequestStatus.APPROVED).count()
            rejected = session.query(AdminRequest).filter(AdminRequest.status == RequestStatus.REJECTED).count()
            
            return {
                'total_requests': total,
                'pending_requests': pending,
                'approved_requests': approved,
                'rejected_requests': rejected
            }
