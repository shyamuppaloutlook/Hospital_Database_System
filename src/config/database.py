"""
Database Configuration Module
SOLID Principles: Single Responsibility - Handles only database configuration
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

load_dotenv()

class DatabaseConfig:
    """Database configuration class following Single Responsibility Principle"""
    
    def __init__(self):
        self.database_url = os.getenv('DATABASE_URL', 'sqlite:///hospital.db')
        self.engine = None
        self.SessionLocal = None
        self.Base = declarative_base()
    
    def initialize(self):
        """Initialize database connection"""
        self.engine = create_engine(
            self.database_url,
            echo=os.getenv('DB_ECHO', 'False').lower() == 'true'
        )
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        return self.engine
    
    def get_session(self):
        """Get database session"""
        if self.SessionLocal is None:
            self.initialize()
        return self.SessionLocal()
    
    def create_tables(self):
        """Create all database tables"""
        if self.engine is None:
            self.initialize()
        self.Base.metadata.create_all(bind=self.engine)

# Global database instance
db_config = DatabaseConfig()
