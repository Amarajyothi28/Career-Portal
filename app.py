"""
app.py
------
Main Flask application for the Academia-Industry Collaboration Portal.

Run with:  python app.py
Then open: http://127.0.0.1:5000
"""

import os
import random
from functools import wraps
from datetime import datetime
from questions import get_questions
from ai_service import get_ai_response
from coding_questions import CODING_QUESTIONS

from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash, Response, stream_with_context
from werkzeug.security import generate_password_hash, check_password_hash

from models import (db, User, StudentProfile, CompanyProfile, InstitutionProfile,
                     SkillResult, IndustryRequirement, Course, CourseEnrollment,
                     Job, Application, SKILL_LIST)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_DIR = os.path.join(BASE_DIR, "database")
os.makedirs(DB_DIR, exist_ok=True)
DB_PATH = os.path.join(DB_DIR, "careerportal.db")

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DB_PATH}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


# ---------------------------------------------------------------------------
# Helpers / decorators
# ---------------------------------------------------------------------------

def login_required(role=None):
    def decorator(f):
        @wraps(f)
        def wrapped(*args, **kwargs):
            if "user_id" not in session:
                return redirect(url_for("login", role=role or "student"))
            if role and session.get("role") != role:
                flash("Please log in with the correct account type.", "error")
                return redirect(url_for("login", role=role))
            return f(*args, **kwargs)
        return wrapped
    return decorator


def current_student():
    if session.get("role") != "student":
        return None
    return StudentProfile.query.filter_by(user_id=session["user_id"]).first()


def current_company():
    if session.get("role") != "company":
        return None
    return CompanyProfile.query.filter_by(user_id=session["user_id"]).first()


def current_institution():
    if session.get("role") != "institution":
        return None
    return InstitutionProfile.query.filter_by(user_id=session["user_id"]).first()


def skill_level(pct):
    if pct >= 75:
        return "Advanced"
    if pct >= 50:
        return "Intermediate"
    return "Beginner"


def compute_gap_analysis(student, role_name):
    """Compare a student's verified scores against a role's industry requirement."""
    req_row = IndustryRequirement.query.filter_by(role_name=role_name).first()
    if not req_row:
        return None
    verified = student.verified_scores()
    results = []
    for skill, required in req_row.requirements.items():
        student_score = verified.get(skill, 0)
        gap = required - student_score
        if student_score >= required:
            status = "Meets Requirement"
        elif student_score == 0:
            status = "Major Skill Gap"
        elif gap > 20:
            status = "Major Skill Gap"
        else:
            status = "Skill Gap"
        results.append({
            "skill": skill, "student": student_score, "required": required,
            "gap": max(gap, 0), "status": status
        })
    # Overall readiness: average of (min(student/required,1))*100 across required skills
    if results:
        ratios = [min(r["student"] / r["required"], 1.0) if r["required"] else 1.0 for r in results]
        readiness = round(sum(ratios) / len(ratios) * 100)
    else:
        readiness = 0
    return {"role": role_name, "results": results, "readiness": readiness}


def job_eligibility(student, job):
    """Return (eligible: bool, reasons: list[str]) using VERIFIED scores only."""
    verified = student.verified_scores()
    reasons = []
    eligible = True
    for skill, required in job.required_skills.items():
        got = verified.get(skill, 0)
        if got < required:
            eligible = False
            reasons.append(f"{skill} skill below required level ({got}% / needs {required}%)")
    if job.branch and job.branch != "Any" and student.branch and job.branch != student.branch:
        eligible = False
        reasons.append(f"Branch mismatch (job requires {job.branch})")
    return eligible, reasons


# ---------------------------------------------------------------------------
# Public / landing / auth routes
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/login/<role>", methods=["GET", "POST"])
def login(role):
    if role not in ("student", "company", "institution"):
        role = "student"
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = User.query.filter_by(username=username, role=role).first()
        if user and check_password_hash(user.password, password):
            session["user_id"] = user.id
            session["role"] = user.role
            session["username"] = user.username
            flash(f"Welcome back, {username}!", "success")
            return redirect(url_for(f"{role}_dashboard"))
        flash("Invalid username or password.", "error")
    return render_template("login.html", role=role)


@app.route("/register/<role>", methods=["GET", "POST"])
def register(role):
    if role not in ("student", "company", "institution"):
        role = "student"
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if not username or not password:
            flash("Username and password are required.", "error")
            return render_template("register.html", role=role)
        if User.query.filter_by(username=username).first():
            flash("Username already taken.", "error")
            return render_template("register.html", role=role)

        user = User(username=username, password=generate_password_hash(password), role=role)
        db.session.add(user)
        db.session.commit()

        if role == "student":
            sp = StudentProfile(user_id=user.id, full_name=request.form.get("full_name", ""),
                                 email=request.form.get("email", ""))
            db.session.add(sp)
        elif role == "company":
            cp = CompanyProfile(user_id=user.id, company_name=request.form.get("company_name", ""))
            db.session.add(cp)
        elif role == "institution":
            ip = InstitutionProfile(user_id=user.id, institution_name=request.form.get("institution_name", ""))
            db.session.add(ip)
        db.session.commit()

        session["user_id"] = user.id
        session["role"] = user.role
        session["username"] = user.username
        flash("Account created successfully!", "success")
        return redirect(url_for(f"{role}_dashboard"))
    return render_template("register.html", role=role)


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("index"))


# ---------------------------------------------------------------------------
# STUDENT MODULE
# ---------------------------------------------------------------------------

@app.route("/student/dashboard")
@login_required("student")
def student_dashboard():
    student = current_student()
    verified = student.verified_scores()
    avg_score = round(sum(verified.values()) / len(verified)) if verified else 0
    applications = Application.query.filter_by(student_id=student.id).count()
    shortlisted = Application.query.filter_by(student_id=student.id, status="Shortlisted").count()
    return render_template("student_dashboard.html" if os.path.exists(os.path.join(BASE_DIR, "templates", "student_dashboard.html")) else "index.html",
                            student=student, verified=verified, avg_score=avg_score,
                            applications=applications, shortlisted=shortlisted, skills=SKILL_LIST)


@app.route("/student/profile", methods=["GET", "POST"])
@login_required("student")
def student_profile():
    student = current_student()
    if request.method == "POST":
        student.full_name = request.form.get("full_name", "")
        student.email = request.form.get("email", "")
        student.phone = request.form.get("phone", "")
        student.college = request.form.get("college", "")
        student.branch = request.form.get("branch", "")
        student.year = request.form.get("year", "")
        student.education = request.form.get("education", "")
        student.career_goal = request.form.get("career_goal", "")
        student.desired_role = request.form.get("desired_role", "")
        student.self_declared_skills = request.form.get("self_declared_skills", "")
        student.interests = request.form.get("interests", "")
        student.projects = request.form.get("projects", "")
        student.certifications = request.form.get("certifications", "")
        student.bio = request.form.get("bio", "")
        db.session.commit()
        completion = student.profile_completion()
        return jsonify({"success": True, "completion": completion, "full": completion == 100})
    return render_template("student_profile.html", student=student, completion=student.profile_completion())


@app.route("/student/skill-test")
@login_required("student")
def skill_test_home():
    student = current_student()
    verified = student.verified_scores()
    categories = [
        {"group": "technical", "skills": ["Python", "SQL", "Java", "Excel"]},
        {"group": "Aptitude", "skills": ["Aptitude"]},
        {"group": "Verbal", "skills": ["Verbal"]},
        {"group": "Communication (Simulated)", "skills": ["Communication"]},
    ]
    return render_template("skill_test.html", categories=categories, verified=verified)


@app.route("/student/skill-test/<skill>")
@login_required("student")
def skill_test_take(skill):
    if skill not in SKILL_LIST:
        flash("Unknown skill category.", "error")
        return redirect(url_for("skill_test_home"))
    questions = get_questions(skill, limit=6)
    return render_template("skill_test_take.html", skill=skill, questions=questions,
                            is_simulated=(skill == "Communication"))


@app.route("/api/skill-test/submit", methods=["POST"])
@login_required("student")
def api_skill_test_submit():
    student = current_student()
    data = request.get_json()
    skill = data.get("skill")
    answers = data.get("answers", [])  # list of selected option indices
    if skill not in SKILL_LIST:
        return jsonify({"error": "Invalid skill"}), 400

    questions = get_questions(skill, limit=6)
    correct = 0
    for i, q in enumerate(questions):
        if i < len(answers) and answers[i] == q["answer"]:
            correct += 1
    score = round((correct / len(questions)) * 100) if questions else 0

    previous_history = student.skill_history(skill)
    previous_best = previous_history[-1].score if previous_history else None

    result = SkillResult(student_id=student.id, skill=skill, score=score, level=skill_level(score))
    db.session.add(result)
    db.session.commit()

    improvement = None
    if previous_best is not None:
        improvement = score - previous_best

    return jsonify({
        "success": True, "skill": skill, "score": score, "level": skill_level(score),
        "correct": correct, "total": len(questions),
        "qualified": score >= 40,
        "previous_best": previous_best, "improvement": improvement
    })


@app.route("/student/skill-results")
@login_required("student")
def skill_results():
    student = current_student()
    verified = student.verified_scores()
    history = {skill: [{"score": r.score, "date": r.attempted_at.strftime("%d %b %Y")}
                        for r in student.skill_history(skill)] for skill in SKILL_LIST}
    overall = round(sum(verified.values()) / len(verified)) if verified else 0
    strong = [s for s, p in verified.items() if p >= 70]
    weak = [s for s, p in verified.items() if p < 50]
    return render_template("skill_results.html", verified=verified, overall=overall,
                            strong=strong, weak=weak, history=history, skill_level=skill_level)


@app.route("/student/skill-gap-analysis", methods=["GET", "POST"])
@login_required("student")
def skill_gap_analysis():
    student = current_student()
    roles = [r.role_name for r in IndustryRequirement.query.all()]
    selected_role = request.values.get("role") or student.career_goal
    analysis = None
    if selected_role and selected_role in roles:
        analysis = compute_gap_analysis(student, selected_role)
    return render_template("skill_analysis.html", roles=roles, selected_role=selected_role, analysis=analysis)


@app.route("/student/ai-guidance", methods=["GET"])
@login_required("student")
def ai_guidance():

    student = current_student()

    roles = [r.role_name for r in IndustryRequirement.query.all()]

    selected_role = request.args.get("role")

    guidance = None

    if selected_role:

        analysis = compute_gap_analysis(student, selected_role)

        if analysis:

            results = analysis.get("results", [])

            weak_skills = []
            strong_skills = []

            for result in results:

                skill = result.get("skill")
                status = result.get("status")

                if status == "Meets Requirement":
                    strong_skills.append(skill)
                else:
                    weak_skills.append(skill)

            guidance = {
                "summary": f"Your career guidance for {selected_role} is based on your current verified skills.",
                "strengths": strong_skills,
                "improvements": weak_skills
            }

    return render_template(
        "ai_guidance.html",
        roles=roles,
        student=student,
        selected_role=selected_role,
        guidance=guidance
    )

@app.route("/api/ai-guidance", methods=["POST"])
@login_required("student")
def api_ai_guidance():

    student = current_student()

    data = request.get_json() or {}

    question = data.get("question", "").strip()

    role = data.get("role") or student.career_goal

    # Get previous conversation from the browser
    history = data.get("history", [])

    if not question:
        return jsonify({
            "answer": "Please enter a question."
        }), 400

    context = {
        "student_name": student.full_name or session.get("username"),
        "career_goal": student.career_goal,
        "target_role": role,
        "verified_scores": student.verified_scores(),
    }

    if role:

        analysis = compute_gap_analysis(student, role)

        if analysis:

            context["gap_analysis"] = analysis["results"]
            context["readiness"] = analysis["readiness"]

        else:

            context["gap_analysis"] = []
            context["readiness"] = None

    else:

        context["gap_analysis"] = []
        context["readiness"] = None


    def generate():

        from ai_service import stream_ai_response

        for chunk in stream_ai_response(
            question,
            context,
            history
        ):

            yield chunk


    return Response(
        stream_with_context(generate()),
        mimetype="text/plain"
    )

@app.route("/student/learning")
@login_required("student")
def learning():
    student = current_student()
    role = request.args.get("role") or student.career_goal
    analysis = compute_gap_analysis(student, role) if role else None

    weak_skills = []
    if analysis:
        weak_skills = [r["skill"] for r in analysis["results"] if r["status"] != "Meets Requirement"]
    if not weak_skills:
        verified = student.verified_scores()
        weak_skills = [s for s, p in verified.items() if p < 60] or ["Python"]

    recommended_courses = Course.query.filter(Course.skill.in_(weak_skills)).all()
    enrollments = {e.course_id: e for e in student.enrollments}

    roadmap_phases = []
    for i, skill in enumerate(weak_skills[:5], start=1):
        roadmap_phases.append({"phase": i, "title": f"{skill} Improvement"})
    roadmap_phases.append({"phase": len(roadmap_phases) + 1, "title": "Mock Assessment"})
    roadmap_phases.append({"phase": len(roadmap_phases) + 1, "title": "Retest"})
    roadmap_phases.append({"phase": len(roadmap_phases) + 1, "title": "Internship Eligibility"})

    return render_template("learning.html", courses=recommended_courses, enrollments=enrollments,
                            weak_skills=weak_skills, roadmap_phases=roadmap_phases, role=role)


@app.route("/api/course/<int:course_id>/enroll", methods=["POST"])
@login_required("student")
def api_course_enroll(course_id):
    student = current_student()
    existing = CourseEnrollment.query.filter_by(student_id=student.id, course_id=course_id).first()
    if not existing:
        existing = CourseEnrollment(student_id=student.id, course_id=course_id, progress=10)
        db.session.add(existing)
    else:
        existing.progress = min(existing.progress + 30, 100)
        existing.completed = existing.progress >= 100
    db.session.commit()
    return redirect(url_for("learning"))


@app.route("/student/resume")
@login_required("student")
def resume():
    student = current_student()
    verified = student.verified_scores()
    self_declared = [s.strip() for s in (student.self_declared_skills or "").split(",") if s.strip()]
    return render_template("resume.html", student=student, verified=verified,
                            self_declared=self_declared, skill_level=skill_level,
                            generated_on=datetime.utcnow().strftime("%d %B %Y"))


@app.route("/student/internships")
@login_required("student")
def internships():
    student = current_student()
    jobs = Job.query.order_by(Job.posted_at.desc()).all()
    applied_ids = {a.job_id for a in Application.query.filter_by(student_id=student.id).all()}
    job_data = []
    for job in jobs:
        eligible, reasons = job_eligibility(student, job)
        job_data.append({"job": job, "eligible": eligible, "reasons": reasons,
                          "applied": job.id in applied_ids})
    return render_template("internships.html", job_data=job_data)


@app.route("/api/internships/<int:job_id>/apply", methods=["POST"])
@login_required("student")
def api_apply(job_id):
    student = current_student()
    job = Job.query.get_or_404(job_id)
    eligible, reasons = job_eligibility(student, job)
    if not eligible:
        return jsonify({"success": False, "message": "Not eligible: " + "; ".join(reasons)}), 400
    existing = Application.query.filter_by(student_id=student.id, job_id=job_id).first()
    if existing:
        return jsonify({"success": False, "message": "Already applied."}), 400
    app_row = Application(student_id=student.id, job_id=job_id)
    db.session.add(app_row)
    db.session.commit()
    return jsonify({"success": True, "message": "Application submitted!"})


# ---------------------------------------------------------------------------
# COMPANY MODULE
# ---------------------------------------------------------------------------

@app.route("/company/dashboard")
@login_required("company")
def company_dashboard():
    company = current_company()
    jobs = Job.query.filter_by(company_id=company.id).all()
    job_ids = [j.id for j in jobs]
    total_applications = Application.query.filter(Application.job_id.in_(job_ids)).count() if job_ids else 0
    shortlisted = Application.query.filter(Application.job_id.in_(job_ids), Application.status == "Shortlisted").count() if job_ids else 0

    # eligible students count across all jobs (rough aggregate for stats)
    all_students = StudentProfile.query.all()
    eligible_count = 0
    for s in all_students:
        for j in jobs:
            e, _ = job_eligibility(s, j)
            if e:
                eligible_count += 1
                break

    return render_template("company_dashboard.html", company=company, jobs=jobs,
                            active_jobs=len([j for j in jobs if j.job_type == "Job"]),
                            active_internships=len([j for j in jobs if j.job_type == "Internship"]),
                            total_applications=total_applications, shortlisted=shortlisted,
                            eligible_count=eligible_count)


@app.route("/company/profile", methods=["GET", "POST"])
@login_required("company")
def company_profile():
    company = current_company()
    if request.method == "POST":
        company.company_name = request.form.get("company_name", "")
        company.industry = request.form.get("industry", "")
        company.location = request.form.get("location", "")
        company.about = request.form.get("about", "")
        company.recruiter_name = request.form.get("recruiter_name", "")
        db.session.commit()
        flash("Company profile updated.", "success")
        return redirect(url_for("company_profile"))
    return render_template("company_profile.html", company=company)


@app.route("/company/post-job", methods=["GET", "POST"])
@login_required("company")
def post_job():
    company = current_company()
    if request.method == "POST":
        required_skills = {}
        for skill in SKILL_LIST:
            val = request.form.get(f"skill_{skill}")
            if val:
                try:
                    required_skills[skill] = int(val)
                except ValueError:
                    pass
        job = Job(
            company_id=company.id, title=request.form.get("title"), job_type=request.form.get("job_type", "Internship"),
            description=request.form.get("description", ""), required_skills=required_skills,
            branch=request.form.get("branch", "Any"), year=request.form.get("year", "Any"),
            location=request.form.get("location", "Remote"), stipend=request.form.get("stipend", "Not disclosed")
        )
        db.session.add(job)
        db.session.commit()
        flash("Job/Internship posted successfully!", "success")
        return redirect(url_for("company_jobs"))
    return render_template("post_job.html", skills=SKILL_LIST)


@app.route("/company/jobs")
@login_required("company")
def company_jobs():
    company = current_company()
    jobs = Job.query.filter_by(company_id=company.id).order_by(Job.posted_at.desc()).all()
    return render_template("company_jobs.html", jobs=jobs)


@app.route("/company/students", methods=["GET"])
@login_required("company")
def company_students():
    branch = request.args.get("branch", "")
    year = request.args.get("year", "")
    skill = request.args.get("skill", "")
    min_pct = request.args.get("min_pct", "")

    query = StudentProfile.query
    if branch:
        query = query.filter(StudentProfile.branch == branch)
    if year:
        query = query.filter(StudentProfile.year == year)
    students = query.all()

    results = []
    for s in students:
        verified = s.verified_scores()
        if skill and min_pct:
            try:
                min_pct_val = int(min_pct)
            except ValueError:
                min_pct_val = 0
            if verified.get(skill, 0) < min_pct_val:
                continue
        results.append({"student": s, "verified": verified,
                         "overall": round(sum(verified.values()) / len(verified)) if verified else 0})

    results.sort(key=lambda r: r["overall"], reverse=True)
    branches = sorted({s.branch for s in StudentProfile.query.all() if s.branch})
    years = sorted({s.year for s in StudentProfile.query.all() if s.year})
    return render_template("company_students.html", results=results, branches=branches, years=years,
                            skills=SKILL_LIST, filters={"branch": branch, "year": year, "skill": skill, "min_pct": min_pct})


@app.route("/company/student/<int:student_id>")
@login_required("company")
def company_view_student(student_id):
    student = StudentProfile.query.get_or_404(student_id)
    verified = student.verified_scores()
    self_declared = [s.strip() for s in (student.self_declared_skills or "").split(",") if s.strip()]
    roles = [r.role_name for r in IndustryRequirement.query.all()]
    analysis = compute_gap_analysis(student, student.career_goal) if student.career_goal in roles else None
    return render_template("student_report.html", student=student, verified=verified,
                            self_declared=self_declared, analysis=analysis, skill_level=skill_level,
                            viewer_role="company")


@app.route("/api/company/shortlist/<int:student_id>", methods=["POST"])
@login_required("company")
def api_shortlist(student_id):
    company = current_company()
    data = request.get_json() or {}
    job_id = data.get("job_id")
    job = None
    if job_id:
        job = Job.query.filter_by(id=job_id, company_id=company.id).first()
    if not job:
        job = Job.query.filter_by(company_id=company.id).first()
    if not job:
        return jsonify({"success": False, "message": "Post a job first before shortlisting."}), 400

    application = Application.query.filter_by(student_id=student_id, job_id=job.id).first()
    if not application:
        application = Application(student_id=student_id, job_id=job.id, status="Shortlisted")
        db.session.add(application)
    else:
        application.status = "Shortlisted"
    db.session.commit()
    return jsonify({"success": True, "message": "Student Shortlisted Successfully!"})


@app.route("/company/shortlisted")
@login_required("company")
def company_shortlisted():
    company = current_company()
    jobs = Job.query.filter_by(company_id=company.id).all()
    job_ids = [j.id for j in jobs]
    apps = Application.query.filter(Application.job_id.in_(job_ids), Application.status == "Shortlisted").all() if job_ids else []
    data = [{"application": a, "student": StudentProfile.query.get(a.student_id),
             "job": Job.query.get(a.job_id)} for a in apps]
    return render_template("company_shortlisted.html", data=data)


# ---------------------------------------------------------------------------
# INSTITUTION MODULE
# ---------------------------------------------------------------------------

@app.route("/institution/dashboard")
@login_required("institution")
def institution_dashboard():
    institution = current_institution()
    students = StudentProfile.query.filter_by(institution_id=institution.id).all()
    total_students = len(students)
    assessed = [s for s in students if s.skill_results]
    avg_scores = {}
    for skill in SKILL_LIST:
        vals = [s.verified_scores().get(skill) for s in assessed if s.verified_scores().get(skill) is not None]
        avg_scores[skill] = round(sum(vals) / len(vals)) if vals else 0
    overall_avg = round(sum(avg_scores.values()) / len(avg_scores)) if avg_scores else 0

    needing_improvement = 0
    for s in assessed:
        verified = s.verified_scores()
        if verified and (sum(verified.values()) / len(verified)) < 50:
            needing_improvement += 1

    job_ids = [j.id for j in Job.query.all()]
    all_apps = Application.query.filter(Application.student_id.in_([s.id for s in students])).all() if students else []
    internship_progress = len(all_apps)
    placement_progress = len([a for a in all_apps if a.status == "Shortlisted"])

    return render_template("institution_dashboard.html", institution=institution, total_students=total_students,
                            assessed_count=len(assessed), avg_scores=avg_scores, overall_avg=overall_avg,
                            needing_improvement=needing_improvement, internship_progress=internship_progress,
                            placement_progress=placement_progress)


@app.route("/institution/students")
@login_required("institution")
def institution_students():
    institution = current_institution()
    branch = request.args.get("branch", "")
    year = request.args.get("year", "")
    query = StudentProfile.query.filter_by(institution_id=institution.id)
    if branch:
        query = query.filter(StudentProfile.branch == branch)
    if year:
        query = query.filter(StudentProfile.year == year)
    students = query.all()
    results = []
    for s in students:
        verified = s.verified_scores()
        overall = round(sum(verified.values()) / len(verified)) if verified else 0
        results.append({"student": s, "verified": verified, "overall": overall})
    results.sort(key=lambda r: r["overall"])
    branches = sorted({s.branch for s in StudentProfile.query.filter_by(institution_id=institution.id).all() if s.branch})
    years = sorted({s.year for s in StudentProfile.query.filter_by(institution_id=institution.id).all() if s.year})
    return render_template("institution_students.html", results=results, branches=branches, years=years,
                            filters={"branch": branch, "year": year})


@app.route("/institution/student/<int:student_id>")
@login_required("institution")
def institution_view_student(student_id):
    student = StudentProfile.query.get_or_404(student_id)
    verified = student.verified_scores()
    self_declared = [s.strip() for s in (student.self_declared_skills or "").split(",") if s.strip()]
    roles = [r.role_name for r in IndustryRequirement.query.all()]
    analysis = compute_gap_analysis(student, student.career_goal) if student.career_goal in roles else None
    history = {skill: [{"score": r.score, "date": r.attempted_at.strftime("%d %b %Y")}
                        for r in student.skill_history(skill)] for skill in SKILL_LIST}
    return render_template("student_report.html", student=student, verified=verified,
                            self_declared=self_declared, analysis=analysis, skill_level=skill_level,
                            history=history, viewer_role="institution")


@app.route("/institution/skill-analytics")
@login_required("institution")
def institution_skill_analytics():
    institution = current_institution()
    students = StudentProfile.query.filter_by(institution_id=institution.id).all()
    avg_scores = {}
    branch_scores = {}
    for skill in SKILL_LIST:
        vals = [s.verified_scores().get(skill) for s in students if s.verified_scores().get(skill) is not None]
        avg_scores[skill] = round(sum(vals) / len(vals)) if vals else 0

    branches = sorted({s.branch for s in students if s.branch})
    for branch in branches:
        branch_students = [s for s in students if s.branch == branch]
        scores = {}
        for skill in SKILL_LIST:
            vals = [s.verified_scores().get(skill) for s in branch_students if s.verified_scores().get(skill) is not None]
            scores[skill] = round(sum(vals) / len(vals)) if vals else 0
        branch_scores[branch] = scores

    return render_template("institution_analytics.html", avg_scores=avg_scores, branch_scores=branch_scores)


@app.route("/institution/skill-gaps")
@login_required("institution")
def institution_skill_gaps():
    institution = current_institution()
    students = StudentProfile.query.filter_by(institution_id=institution.id).all()

    requirement_map = {}
    for req in IndustryRequirement.query.all():
        for skill, min_pct in req.requirements.items():
            requirement_map[skill] = max(requirement_map.get(skill, 0), min_pct)

    gap_summary = []
    for skill, required in requirement_map.items():
        needing = 0
        vals = []
        for s in students:
            score = s.verified_scores().get(skill)
            if score is not None:
                vals.append(score)
                if score < required:
                    needing += 1
        avg = round(sum(vals) / len(vals)) if vals else 0
        gap_summary.append({"skill": skill, "required": required, "average": avg, "needing_improvement": needing})
    gap_summary.sort(key=lambda x: x["needing_improvement"], reverse=True)

    return render_template("institution_skill_gaps.html", gap_summary=gap_summary)


@app.route("/institution/analytics-placement")
@login_required("institution")
def institution_placement_analytics():
    institution = current_institution()
    students = StudentProfile.query.filter_by(institution_id=institution.id).all()
    student_ids = [s.id for s in students]
    apps = Application.query.filter(Application.student_id.in_(student_ids)).all() if student_ids else []
    internships_applied = len([a for a in apps if Job.query.get(a.job_id) and Job.query.get(a.job_id).job_type == "Internship"])
    jobs_applied = len([a for a in apps if Job.query.get(a.job_id) and Job.query.get(a.job_id).job_type == "Job"])
    shortlisted = len([a for a in apps if a.status == "Shortlisted"])

    year_breakdown = {}
    for s in students:
        year_breakdown.setdefault(s.year or "Unknown", {"total": 0, "applied": 0})
        year_breakdown[s.year or "Unknown"]["total"] += 1
    for a in apps:
        st = StudentProfile.query.get(a.student_id)
        if st:
            year_breakdown.setdefault(st.year or "Unknown", {"total": 0, "applied": 0})
            year_breakdown[st.year or "Unknown"]["applied"] += 1

    return render_template("institution_placement.html", internships_applied=internships_applied,
                            jobs_applied=jobs_applied, shortlisted=shortlisted, year_breakdown=year_breakdown,
                            total_applications=len(apps))

# ---------------------------------------------------------------------------
# Coding Assessment
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# Coding Assessment
# ---------------------------------------------------------------------------
@app.route("/student/coding-test")
@login_required("student")
def coding_test():
    return render_template(
        "anti_cheating_test.html",
        questions=CODING_QUESTIONS
    )

@app.route("/api/coding/run", methods=["POST"])
@login_required("student")
def run_coding_code():

    data = request.get_json() or {}

    question_id = data.get("question_id")
    code = data.get("code", "")
    language = data.get("language", "python").lower()

    try:
        question_id = int(question_id)
    except (TypeError, ValueError):
        return jsonify({
            "success": False,
            "error": "Invalid question ID."
        }), 400

    question = next(
        (
            q for q in CODING_QUESTIONS
            if q["id"] == question_id
        ),
        None
    )

    if not question:
        return jsonify({
            "success": False,
            "error": "Question not found."
        }), 404

    if not code.strip():
        return jsonify({
            "success": False,
            "error": "Please write some code first."
        }), 400

    # ---------------------------------------------------------
    # Current local execution engine supports Python.
    # Java/C/C++ UI selection is supported, but compilation
    # will be added separately.
    # ---------------------------------------------------------

    if language != "python":

        return jsonify({
            "success": False,
            "error": (
                f"{language.upper()} execution is not connected yet. "
                "Python execution is currently enabled."
            )
        }), 400

    # Basic protection for this local demo.
    forbidden = [
        "import ",
        "from ",
        "os.",
        "sys.",
        "subprocess",
        "socket",
        "open(",
        "exec(",
        "eval(",
        "__import__",
        "__builtins__"
    ]

    code_lower = code.lower()

    for word in forbidden:

        if word.lower() in code_lower:

            return jsonify({
                "success": False,
                "error": "This code contains a restricted operation."
            }), 400

    try:

        namespace = {
            "__builtins__": {
                "len": len,
                "range": range,
                "str": str,
                "int": int,
                "float": float,
                "bool": bool,
                "list": list,
                "dict": dict,
                "set": set,
                "tuple": tuple,
                "sum": sum,
                "abs": abs,
                "min": min,
                "max": max,
                "sorted": sorted,
                "enumerate": enumerate,
                "zip": zip
            }
        }

        exec(
            code,
            namespace,
            namespace
        )

        function_name = question["function_name"]

        function = namespace.get(function_name)

        if not callable(function):

            return jsonify({
                "success": False,
                "error": (
                    f"Please define the function "
                    f"{function_name}()."
                )
            })

        passed = 0
        results = []

        for index, test in enumerate(
            question["test_cases"],
            start=1
        ):

            try:

                test_input = test["input"]
                expected = test["expected"]

                # Support one or multiple arguments.
                if isinstance(test_input, tuple):
                    actual = function(*test_input)
                else:
                    actual = function(test_input)

                if actual == expected:

                    passed += 1

                    results.append({
                        "number": index,
                        "passed": True,
                        "expected": expected,
                        "actual": actual
                    })

                else:

                    results.append({
                        "number": index,
                        "passed": False,
                        "expected": expected,
                        "actual": actual
                    })

            except Exception as e:

                results.append({
                    "number": index,
                    "passed": False,
                    "expected": test["expected"],
                    "actual": f"Error: {str(e)}"
                })

        total = len(question["test_cases"])

        score = round(
            (passed / total) * 100
        ) if total else 0

        output_lines = [
            f"Passed: {passed}/{total}",
            f"Score: {score}%"
        ]

        for result in results:

            if result["passed"]:

                output_lines.append(
                    f"✓ Test {result['number']}: Passed"
                )

            else:

                output_lines.append(
                    f"✗ Test {result['number']}: "
                    f"Expected {result['expected']} | "
                    f"Got {result['actual']}"
                )

        return jsonify({
            "success": True,
            "passed": passed,
            "total": total,
            "score": score,
            "results": results,
            "output": "\n".join(output_lines)
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "error": f"Code error: {str(e)}"
        })
# ---------------------------------------------------------------------------
# App bootstrap
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# App bootstrap
# ---------------------------------------------------------------------------

def init_db():
    with app.app_context():
        db.create_all()
        if User.query.count() == 0:
            from seed import seed_all
            seed_all()


# Initialize database when the app starts
init_db()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"\nCareerPortal running at http://127.0.0.1:{port}\n")
    app.run(debug=True, host="0.0.0.0", port=port)
