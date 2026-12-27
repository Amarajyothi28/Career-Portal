"""
seed.py
-------
Populates the SQLite database with realistic demo data so the
platform looks fully alive on first run: demo student/company/
institution logins, industry requirements, courses, jobs, and a
batch of extra institution students for meaningful analytics.

Run automatically by app.py the first time the DB is created.
To reset the demo database, delete database/careerportal.db and
restart the app (see README).
"""

import random
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash
from models import (db, User, StudentProfile, CompanyProfile, InstitutionProfile,
                     SkillResult, IndustryRequirement, Course, Job, SKILL_LIST)


def _level(pct):
    if pct >= 75:
        return "Advanced"
    if pct >= 50:
        return "Intermediate"
    return "Beginner"


def _add_result(student, skill, score, days_ago=0):
    r = SkillResult(
        student_id=student.id, skill=skill, score=score, level=_level(score),
        attempted_at=datetime.utcnow() - timedelta(days=days_ago)
    )
    db.session.add(r)


def seed_all():
    print("Seeding demo data...")

    # ---------------- Industry Requirements ----------------
    requirements = [
        ("Data Analyst", {"Python": 70, "SQL": 60, "Excel": 65, "Aptitude": 60, "Communication": 60}),
        ("Software Developer", {"Python": 65, "Java": 65, "SQL": 50, "Aptitude": 65, "Communication": 55}),
        ("Python Developer", {"Python": 75, "SQL": 50, "Aptitude": 60, "Communication": 50}),
        ("Java Developer", {"Java": 75, "SQL": 50, "Aptitude": 60, "Communication": 50}),
        ("Data Scientist", {"Python": 75, "SQL": 65, "Excel": 55, "Aptitude": 70, "Communication": 55}),
        ("Web Developer", {"Python": 55, "SQL": 45, "Java": 50, "Aptitude": 55, "Communication": 55}),
    ]
    for name, reqs in requirements:
        db.session.add(IndustryRequirement(role_name=name, requirements=reqs))

    # ---------------- Courses ----------------
    course_data = [
        ("SQL Fundamentals", "SQL", "Beginner", "2 hours", "Learn the basics of SELECT, WHERE and filtering data."),
        ("SELECT and WHERE Deep Dive", "SQL", "Beginner", "1.5 hours", "Master filtering, sorting, and simple conditions."),
        ("GROUP BY & Aggregations", "SQL", "Intermediate", "2 hours", "Summarize data using GROUP BY, COUNT, SUM, AVG."),
        ("JOINs Masterclass", "SQL", "Intermediate", "2.5 hours", "Combine data across multiple tables confidently."),
        ("Subqueries & CTEs", "SQL", "Advanced", "2 hours", "Write nested queries and common table expressions."),
        ("Python Basics", "Python", "Beginner", "3 hours", "Variables, loops, conditionals and functions."),
        ("Data Structures in Python", "Python", "Intermediate", "2.5 hours", "Lists, dicts, sets, and tuples in depth."),
        ("OOP in Python", "Python", "Intermediate", "2 hours", "Classes, objects, inheritance and polymorphism."),
        ("Pandas for Data Analysis", "Python", "Advanced", "3 hours", "Data wrangling with Pandas DataFrames."),
        ("Java Syntax Essentials", "Java", "Beginner", "2.5 hours", "Core Java syntax, variables and control flow."),
        ("OOP in Java", "Java", "Intermediate", "2.5 hours", "Classes, inheritance, interfaces and polymorphism."),
        ("Java Collections Framework", "Java", "Advanced", "2 hours", "Lists, Sets, Maps and when to use each."),
        ("Excel Fundamentals", "Excel", "Beginner", "1.5 hours", "Cells, formulas, and basic functions."),
        ("Formulas & Functions", "Excel", "Intermediate", "2 hours", "IF, VLOOKUP, COUNTIF and nested formulas."),
        ("Pivot Tables Masterclass", "Excel", "Intermediate", "2 hours", "Summarize and analyze large datasets fast."),
        ("Data Visualization in Excel", "Excel", "Advanced", "1.5 hours", "Charts and dashboards that tell a story."),
        ("Quantitative Reasoning Basics", "Aptitude", "Beginner", "2 hours", "Speed, time, distance, percentages and ratios."),
        ("Logical Reasoning Patterns", "Aptitude", "Intermediate", "2 hours", "Pattern recognition and puzzle solving."),
        ("Analytical Reasoning Practice", "Aptitude", "Advanced", "2 hours", "Timed practice sets for placement tests."),
        ("Grammar Essentials", "Verbal", "Beginner", "1.5 hours", "Core grammar rules used in professional writing."),
        ("Vocabulary Building", "Verbal", "Intermediate", "1.5 hours", "Expand your professional vocabulary."),
        ("Reading Comprehension Strategies", "Verbal", "Advanced", "1.5 hours", "Techniques to answer comprehension questions faster."),
        ("Professional Communication Basics", "Communication", "Beginner", "1.5 hours", "Emails, tone, and workplace etiquette."),
        ("Interview Communication Skills", "Communication", "Intermediate", "2 hours", "Structuring answers and speaking with confidence."),
        ("Presentation Skills", "Communication", "Advanced", "1.5 hours", "Delivering clear, confident presentations."),
    ]
    for title, skill, diff, dur, desc in course_data:
        db.session.add(Course(title=title, skill=skill, difficulty=diff, duration=dur, description=desc))

    db.session.commit()

    # ---------------- Institution ----------------
    inst_user = User(username="institution1", password=generate_password_hash("institution123"), role="institution")
    db.session.add(inst_user)
    db.session.commit()
    institution = InstitutionProfile(user_id=inst_user.id, institution_name="Nova Institute of Technology",
                                      location="Hyderabad, India",
                                      about="A premier engineering institution focused on industry-ready graduates.")
    db.session.add(institution)
    db.session.commit()

    # ---------------- Companies ----------------
    companies_data = [
        ("techcorp", "TechCorp123", "TechCorp Solutions", "Information Technology", "Bangalore, India",
         "TechCorp Solutions builds enterprise software for global clients.", "Ananya Rao"),
        ("datawiseinc", "Datawise123", "DataWise Analytics", "Data & Analytics", "Pune, India",
         "DataWise Analytics helps businesses make data-driven decisions.", "Rohit Mehta"),
        ("brightsoft", "Bright123", "BrightSoft Labs", "Software Development", "Hyderabad, India",
         "BrightSoft Labs is a fast-growing product startup building SaaS tools.", "Kavya Iyer"),
    ]
    companies = []
    for uname, pwd, cname, industry, loc, about, recruiter in companies_data:
        u = User(username=uname, password=generate_password_hash(pwd), role="company")
        db.session.add(u)
        db.session.commit()
        cp = CompanyProfile(user_id=u.id, company_name=cname, industry=industry, location=loc,
                             about=about, recruiter_name=recruiter)
        db.session.add(cp)
        db.session.commit()
        companies.append(cp)

    # ---------------- Jobs / Internships ----------------
    jobs_data = [
        (companies[0], "Data Analyst Intern", "Internship",
         "Work with the analytics team to build dashboards and reports.",
         {"Python": 70, "SQL": 60, "Excel": 65}, "CSE", "3rd Year", "Bangalore", "₹15,000/month"),
        (companies[0], "Software Developer - Fresher", "Job",
         "Build and maintain backend services for our enterprise clients.",
         {"Python": 65, "Java": 60, "SQL": 50}, "CSE", "4th Year", "Bangalore", "₹6.5 LPA"),
        (companies[1], "Data Analyst", "Job",
         "Analyze large datasets and present insights to stakeholders.",
         {"Python": 70, "SQL": 60, "Excel": 65, "Communication": 60}, "Any", "4th Year", "Pune", "₹7 LPA"),
        (companies[1], "Data Science Intern", "Internship",
         "Support the data science team with model building and evaluation.",
         {"Python": 75, "SQL": 65, "Aptitude": 70}, "CSE", "3rd Year", "Pune", "₹20,000/month"),
        (companies[2], "Java Developer", "Job",
         "Develop scalable backend microservices in Java.",
         {"Java": 75, "SQL": 50, "Aptitude": 60}, "CSE", "4th Year", "Hyderabad", "₹8 LPA"),
        (companies[2], "Web Developer Intern", "Internship",
         "Build and maintain internal web tools and dashboards.",
         {"Python": 55, "SQL": 45, "Java": 50}, "Any", "2nd Year", "Remote", "₹10,000/month"),
    ]
    for company, title, jtype, desc, reqs, branch, year, loc, stipend in jobs_data:
        db.session.add(Job(company_id=company.id, title=title, job_type=jtype, description=desc,
                            required_skills=reqs, branch=branch, year=year, location=loc, stipend=stipend))
    db.session.commit()

    # ---------------- Demo Students (with login) ----------------
    def make_student(username, password, full_name, branch, year, goal, skills_now, skills_before=None,
                      certs="", projects="", interests="", bio=""):
        u = User(username=username, password=generate_password_hash(password), role="student")
        db.session.add(u)
        db.session.commit()
        sp = StudentProfile(user_id=u.id, full_name=full_name, email=f"{username}@example.com",
                             phone="9876543210", college=institution.institution_name, branch=branch, year=year,
                             education="B.Tech", career_goal=goal, desired_role=goal,
                             self_declared_skills=", ".join(skills_now.keys()),
                             interests=interests, projects=projects, certifications=certs, bio=bio,
                             institution_id=institution.id)
        db.session.add(sp)
        db.session.commit()
        if skills_before:
            for skill, score in skills_before.items():
                _add_result(sp, skill, score, days_ago=20)
        for skill, score in skills_now.items():
            _add_result(sp, skill, score, days_ago=1)
        return sp

    # Student 1 - strong performer, demo-ready for full flow
    make_student(
        "student1", "student123", "Aarav Sharma", "CSE", "3rd Year", "Data Analyst",
        skills_now={"Python": 82, "SQL": 65, "Java": 70, "Excel": 72, "Aptitude": 84, "Verbal": 68, "Communication": 75},
        certs="Google Data Analytics Certificate", projects="Sales Dashboard using Python & Power BI; College Attendance Tracker",
        interests="Data Analytics, Machine Learning", bio="Final-stretch CSE student passionate about turning data into decisions."
    )

    # Student 2 - weaker in SQL/Excel, good for showing gap analysis + improvement story
    make_student(
        "student2", "student123", "Priya Nair", "CSE", "2nd Year", "Data Analyst",
        skills_now={"Python": 55, "SQL": 48, "Java": 60, "Excel": 48, "Aptitude": 70, "Verbal": 62, "Communication": 58},
        skills_before={"Python": 50, "SQL": 30, "Java": 55, "Excel": 40, "Aptitude": 65, "Verbal": 58, "Communication": 50},
        certs="", projects="Personal Expense Tracker (Python)",
        interests="Web Development", bio="Second-year student exploring data and web development."
    )

    # ---------------- Extra institution students for analytics (no login needed) ----------------
    branches = ["CSE", "ECE", "EEE", "MECH"]
    years = ["1st Year", "2nd Year", "3rd Year", "4th Year"]
    first_names = ["Rahul", "Sneha", "Vikram", "Anjali", "Karthik", "Divya", "Arjun", "Meera", "Sanjay", "Pooja",
                   "Rohan", "Ishita", "Varun", "Neha", "Aditya", "Kavya", "Manish", "Riya", "Suresh", "Tanvi",
                   "Nikhil", "Swati", "Harsh", "Ananya", "Deepak", "Shreya", "Vishal", "Simran", "Gaurav", "Nisha"]

    for i, fname in enumerate(first_names):
        uname = f"auto_student_{i+1}"
        u = User(username=uname, password=generate_password_hash("demo123"), role="student")
        db.session.add(u)
        db.session.commit()
        branch = random.choice(branches)
        year = random.choice(years)
        sp = StudentProfile(user_id=u.id, full_name=f"{fname} Kumar", email=f"{uname}@example.com",
                             phone="9000000000", college=institution.institution_name, branch=branch, year=year,
                             education="B.Tech", career_goal=random.choice(["Data Analyst", "Software Developer", "Web Developer"]),
                             desired_role=random.choice(["Data Analyst", "Software Developer"]),
                             self_declared_skills="Python, SQL", institution_id=institution.id)
        db.session.add(sp)
        db.session.commit()
        # Randomized but realistic verified scores - SQL and Communication intentionally weaker on average
        base_scores = {
            "Python": random.randint(35, 90),
            "SQL": random.randint(20, 70),
            "Java": random.randint(30, 85),
            "Excel": random.randint(30, 80),
            "Aptitude": random.randint(40, 90),
            "Verbal": random.randint(35, 85),
            "Communication": random.randint(25, 75),
        }
        for skill, score in base_scores.items():
            _add_result(sp, skill, score, days_ago=random.randint(1, 15))

    db.session.commit()
    print("Seeding complete.")