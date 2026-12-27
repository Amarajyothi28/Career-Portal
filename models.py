"""
models.py
---------
All database models for the Academia-Industry Collaboration Portal.
Uses SQLite via Flask-SQLAlchemy. Kept intentionally simple so a
2nd-year engineering student can read and extend it.

Skills tracked by the platform (kept consistent everywhere):
    Python, SQL, Java, Excel, Aptitude, Verbal, Communication
"""

from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
import json

db = SQLAlchemy()

SKILL_LIST = ["Python", "SQL", "Java", "Excel", "Aptitude", "Verbal", "Communication"]


class JSONText(db.TypeDecorator):
    """Store a Python dict/list as JSON text in a SQLite column."""
    impl = db.Text
    cache_ok = True

    def process_bind_param(self, value, dialect):
        if value is None:
            return json.dumps({})
        return json.dumps(value)

    def process_result_value(self, value, dialect):
        if not value:
            return {}
        return json.loads(value)


class User(db.Model):
    """Base login account. role = 'student' | 'company' | 'institution'"""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)  # hashed
    role = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    student_profile = db.relationship("StudentProfile", backref="user", uselist=False, cascade="all, delete-orphan")
    company_profile = db.relationship("CompanyProfile", backref="user", uselist=False, cascade="all, delete-orphan")
    institution_profile = db.relationship("InstitutionProfile", backref="user", uselist=False, cascade="all, delete-orphan")


class StudentProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    full_name = db.Column(db.String(120), default="")
    email = db.Column(db.String(120), default="")
    phone = db.Column(db.String(20), default="")
    college = db.Column(db.String(150), default="")
    branch = db.Column(db.String(80), default="")
    year = db.Column(db.String(20), default="")
    education = db.Column(db.String(150), default="")
    career_goal = db.Column(db.String(150), default="")
    desired_role = db.Column(db.String(120), default="")
    interests = db.Column(db.String(250), default="")
    projects = db.Column(db.Text, default="")
    certifications = db.Column(db.Text, default="")
    bio = db.Column(db.Text, default="")

    # Self declared technical skills, comma separated free text
    self_declared_skills = db.Column(db.Text, default="")

    institution_id = db.Column(db.Integer, db.ForeignKey("institution_profile.id"), nullable=True)

    skill_results = db.relationship("SkillResult", backref="student", cascade="all, delete-orphan")
    applications = db.relationship("Application", backref="student", cascade="all, delete-orphan")
    enrollments = db.relationship("CourseEnrollment", backref="student", cascade="all, delete-orphan")

    def profile_completion(self):
        fields = [self.full_name, self.email, self.phone, self.college, self.branch,
                  self.year, self.education, self.career_goal, self.desired_role,
                  self.self_declared_skills, self.interests, self.projects,
                  self.certifications, self.bio]
        filled = sum(1 for f in fields if f and str(f).strip())
        return round((filled / len(fields)) * 100)

    def verified_scores(self):
        """Return dict of latest verified score per skill, e.g. {'Python': 72}"""
        latest = {}
        for r in sorted(self.skill_results, key=lambda x: x.attempted_at):
            latest[r.skill] = r.score
        return latest

    def skill_history(self, skill):
        return sorted([r for r in self.skill_results if r.skill == skill], key=lambda x: x.attempted_at)


class SkillResult(db.Model):
    """One assessment attempt for one skill."""
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("student_profile.id"), nullable=False)
    skill = db.Column(db.String(50), nullable=False)
    score = db.Column(db.Integer, nullable=False)  # percentage 0-100
    level = db.Column(db.String(20), default="Beginner")
    attempted_at = db.Column(db.DateTime, default=datetime.utcnow)


class IndustryRequirement(db.Model):
    """Required minimum skill % for a given job role."""
    id = db.Column(db.Integer, primary_key=True)
    role_name = db.Column(db.String(100), nullable=False)
    requirements = db.Column(JSONText)  # {"Python": 70, "SQL": 60, ...}


class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    skill = db.Column(db.String(50), nullable=False)
    difficulty = db.Column(db.String(20), default="Beginner")
    duration = db.Column(db.String(50), default="2 hours")
    description = db.Column(db.Text, default="")


class CourseEnrollment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("student_profile.id"), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey("course.id"), nullable=False)
    progress = db.Column(db.Integer, default=0)  # 0-100
    completed = db.Column(db.Boolean, default=False)
    started_at = db.Column(db.DateTime, default=datetime.utcnow)

    course = db.relationship("Course")


class CompanyProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    company_name = db.Column(db.String(150), default="")
    industry = db.Column(db.String(100), default="")
    location = db.Column(db.String(100), default="")
    about = db.Column(db.Text, default="")
    recruiter_name = db.Column(db.String(120), default="")

    jobs = db.relationship("Job", backref="company", cascade="all, delete-orphan")


class InstitutionProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    institution_name = db.Column(db.String(150), default="")
    location = db.Column(db.String(100), default="")
    about = db.Column(db.Text, default="")

    students = db.relationship("StudentProfile", backref="institution")


class Job(db.Model):
    """A job or internship listing."""
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey("company_profile.id"), nullable=False)
    title = db.Column(db.String(150), nullable=False)
    job_type = db.Column(db.String(20), default="Internship")  # Internship | Job
    description = db.Column(db.Text, default="")
    required_skills = db.Column(JSONText)  # {"Python": 70, "SQL": 60}
    branch = db.Column(db.String(80), default="Any")
    year = db.Column(db.String(20), default="Any")
    location = db.Column(db.String(100), default="Remote")
    stipend = db.Column(db.String(50), default="Not disclosed")
    posted_at = db.Column(db.DateTime, default=datetime.utcnow)

    applications = db.relationship("Application", backref="job", cascade="all, delete-orphan")


class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("student_profile.id"), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey("job.id"), nullable=False)
    status = db.Column(db.String(20), default="Applied")  # Applied | Shortlisted
    applied_at = db.Column(db.DateTime, default=datetime.utcnow)