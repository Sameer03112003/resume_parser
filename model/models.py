from sqlalchemy import (
    Column, Integer, String, Text, ForeignKey,
    DECIMAL, JSON, TIMESTAMP, UniqueConstraint, Boolean,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import datetime

# Use the shared Base from db_connecton so metadata is consistent across the app.
from utils.db_connecton import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)

    is_active = Column(Boolean, default=True)
    is_admin = Column(Boolean, default=False)

    created_at = Column(TIMESTAMP, server_default=func.now())

    otp_code = Column(String, nullable=True)
    otp_expires_at = Column(TIMESTAMP, nullable=True)
    is_verified = Column(Boolean, default=False)


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True)

    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)

    min_experience_years = Column(DECIMAL(4, 1), nullable=False)
    max_experience_years = Column(DECIMAL(4, 1), nullable=True)

    created_at = Column(TIMESTAMP, server_default=func.now())

    skills = relationship("JobSkill", back_populates="job", cascade="all, delete")


class JobSkill(Base):
    __tablename__ = "job_skills"

    id = Column(Integer, primary_key=True)

    job_id = Column(
        Integer,
        ForeignKey("jobs.id", ondelete="CASCADE"),
        nullable=False
    )

    skill = Column(String(100), nullable=False)

    # critical / important / optional (dynamic, no enum)
    importance = Column(String(50), nullable=False)

    job = relationship("Job", back_populates="skills")


class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True)

    name = Column(String(255))
    email = Column(String(255))

    total_experience_years = Column(DECIMAL(4, 1))

    created_at = Column(TIMESTAMP, server_default=func.now())

    resume = relationship(
        "Resume",
        back_populates="candidate",
        uselist=False,
        cascade="all, delete"
    )

    skills = relationship(
        "CandidateSkill",
        back_populates="candidate",
        cascade="all, delete"
    )



class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True)

    candidate_id = Column(
        Integer,
        ForeignKey("candidates.id", ondelete="CASCADE"),
        nullable=False
    )

    parsed_json = Column(JSON, nullable=False)

    created_at = Column(TIMESTAMP, server_default=func.now())

    candidate = relationship("Candidate", back_populates="resume")



class CandidateSkill(Base):
    __tablename__ = "candidate_skills"

    id = Column(Integer, primary_key=True)

    candidate_id = Column(
        Integer,
        ForeignKey("candidates.id", ondelete="CASCADE"),
        nullable=False
    )

    skill = Column(String(100), nullable=False)

    depth_score = Column(DECIMAL(3, 2))        # 0–5
    years_of_experience = Column(DECIMAL(4, 1))
    last_used_year = Column(Integer)

    candidate = relationship("Candidate", back_populates="skills")


class CandidateJobFit(Base):
    __tablename__ = "candidate_job_fit"
    __table_args__ = (
        UniqueConstraint("job_id", "candidate_id", name="uq_job_candidate"),
    )

    id = Column(Integer, primary_key=True)

    job_id = Column(
        Integer,
        ForeignKey("jobs.id", ondelete="CASCADE"),
        nullable=False
    )

    candidate_id = Column(
        Integer,
        ForeignKey("candidates.id", ondelete="CASCADE"),
        nullable=False
    )

    skill_score = Column(DECIMAL(4, 3))        # 0–1
    experience_score = Column(DECIMAL(4, 3))   # 0–1
    similarity_score = Column(DECIMAL(4, 3))   # 0–1

    final_score = Column(DECIMAL(4, 3), nullable=False)  # 0–1

    created_at = Column(TIMESTAMP, server_default=func.now())


class FitReason(Base):
    __tablename__ = "fit_reasons"

    id = Column(Integer, primary_key=True)

    fit_id = Column(
        Integer,
        ForeignKey("candidate_job_fit.id", ondelete="CASCADE"),
        nullable=False
    )

    type = Column(String(50), nullable=False)

    reason = Column(Text, nullable=False)
