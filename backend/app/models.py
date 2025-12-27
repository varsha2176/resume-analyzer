from sqlalchemy import create_engine, Column, Integer, String, Text, Float, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from app.config import Config

Base = declarative_base()

class Resume(Base):
    """Resume model for storing parsed resume data"""
    __tablename__ = 'resumes'
    
    id = Column(Integer, primary_key=True)
    filename = Column(String(255), nullable=False)
    candidate_name = Column(String(255))
    email = Column(String(255))
    phone = Column(String(50))
    
    # Parsed data stored as JSON
    skills = Column(JSON)
    experience = Column(JSON)
    education = Column(JSON)
    certifications = Column(JSON)
    
    # Text content
    raw_text = Column(Text)
    
    # Metadata
    years_of_experience = Column(Float, default=0.0)
    highest_degree = Column(String(100))
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'filename': self.filename,
            'candidate_name': self.candidate_name,
            'email': self.email,
            'phone': self.phone,
            'skills': self.skills,
            'experience': self.experience,
            'education': self.education,
            'certifications': self.certifications,
            'years_of_experience': self.years_of_experience,
            'highest_degree': self.highest_degree,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'raw_text': self.raw_text
        }


class Job(Base):
    """Job description model"""
    __tablename__ = 'jobs'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    company = Column(String(255))
    location = Column(String(255))
    
    # Job requirements
    required_skills = Column(JSON)
    preferred_skills = Column(JSON)
    required_experience = Column(Float)  # Years
    required_education = Column(String(100))
    
    # Full description
    description = Column(Text)
    responsibilities = Column(JSON)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'title': self.title,
            'company': self.company,
            'location': self.location,
            'required_skills': self.required_skills,
            'preferred_skills': self.preferred_skills,
            'required_experience': self.required_experience,
            'required_education': self.required_education,
            'description': self.description,
            'responsibilities': self.responsibilities,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Match(Base):
    """Match results between resume and job"""
    __tablename__ = 'matches'
    
    id = Column(Integer, primary_key=True)
    resume_id = Column(Integer, nullable=False)
    job_id = Column(Integer, nullable=False)
    
    # Scores
    overall_score = Column(Float)
    skill_score = Column(Float)
    experience_score = Column(Float)
    education_score = Column(Float)
    keyword_score = Column(Float)
    
    # Analysis
    matched_skills = Column(JSON)
    missing_skills = Column(JSON)
    skill_gap = Column(JSON)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'resume_id': self.resume_id,
            'job_id': self.job_id,
            'overall_score': round(self.overall_score, 2) if self.overall_score else 0,
            'skill_score': round(self.skill_score, 2) if self.skill_score else 0,
            'experience_score': round(self.experience_score, 2) if self.experience_score else 0,
            'education_score': round(self.education_score, 2) if self.education_score else 0,
            'keyword_score': round(self.keyword_score, 2) if self.keyword_score else 0,
            'matched_skills': self.matched_skills,
            'missing_skills': self.missing_skills,
            'skill_gap': self.skill_gap,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


# Database engine and session
engine = create_engine(Config.DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """Initialize database tables"""
    Base.metadata.create_all(bind=engine)

def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()