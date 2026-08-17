from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from PyPDF2 import PdfReader
import os

from config import Config
from models import db, User

from resume_analyzer import (
    analyze_resume,
    compare_with_job_description,
    get_resume_status
)

from interview_questions import generate_questions


# ==========================================
# Flask App Configuration
# ==========================================

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)


# ==========================================
# Create Database
# ==========================================

with app.app_context():
    db.create_all()


# ==========================================
# Home
# ==========================================

@app.route("/")
def home():

    return render_template("index.html")


# ==========================================
# Register
# ==========================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        # Check whether email already exists
        existing_user = User.query.filter_by(email=email).first()

        if existing_user:

            return render_template(
                "register.html",
                error="An account with this email already exists."
            )

        # Hash password before storing
        hashed_password = generate_password_hash(password)

        user = User(
            full_name=full_name,
            email=email,
            password=hashed_password
        )

        db.session.add(user)
        db.session.commit()

        return redirect("/login")

    return render_template("register.html")


# ==========================================
# Login
# ==========================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = User.query.filter_by(email=email).first()

        if user:

            if check_password_hash(user.password, password):

                session["user_id"] = user.id
                session["user_name"] = user.full_name

                return redirect("/dashboard")

            return render_template(
                "login.html",
                error="Incorrect password. Please try again."
            )

        return render_template(
            "login.html",
            error="No account found with this email."
        )

    return render_template("login.html")


# ==========================================
# Dashboard
# ==========================================

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:

        return redirect("/login")

    return render_template(
        "dashboard.html",
        user_name=session["user_name"]
    )


# ==========================================
# Resume Analyzer
# ==========================================

@app.route("/resume-analyzer", methods=["GET", "POST"])
def resume_analyzer():

    if request.method == "POST":

        resume = request.files.get("resume")

        job_description = request.form.get(
            "job_description",
            ""
        ).strip().lower()

        # Check uploaded file
        if not resume or not resume.filename:

            return render_template(
                "resume_analyzer.html",
                error="Please upload a PDF file."
            )

        if not resume.filename.lower().endswith(".pdf"):

            return render_template(
                "resume_analyzer.html",
                error="Please upload a PDF file."
            )

        # Create uploads folder
        upload_folder = "uploads"

        os.makedirs(upload_folder, exist_ok=True)

        # Make filename safe
        filename = secure_filename(resume.filename)

        file_path = os.path.join(
            upload_folder,
            filename
        )

        try:

            # Save uploaded PDF
            resume.save(file_path)

            # Read PDF
            reader = PdfReader(file_path)

            text = ""

            for page in reader.pages:

                extracted = page.extract_text()

                if extracted:

                    text += extracted + "\n"

        except Exception:

            return render_template(
                "resume_analyzer.html",
                error="Unable to read the uploaded PDF."
            )

        finally:

            # Remove uploaded file after processing
            if os.path.exists(file_path):

                os.remove(file_path)

        # ==========================================
        # Resume Analysis
        # ==========================================

        score, results, suggestions = analyze_resume(text)

        # Resume Status
        status = get_resume_status(score)

        # Extract Skills
        found_skills = results["Skills"]

        # ==========================================
        # Job Description Matching
        # ==========================================

        matched, missing, match_percentage = (
            compare_with_job_description(
                found_skills,
                job_description
            )
        )

        # ==========================================
        # Interview Questions
        # ==========================================

        questions = generate_questions(text)

        # ==========================================
        # Display Result
        # ==========================================

        return render_template(
            "resume_result.html",

            resume_text=text,

            score=score,

            results=results,

            suggestions=suggestions,

            status=status,

            matched=matched,

            missing=missing,

            match_percentage=match_percentage,

            questions=questions
        )

    return render_template("resume_analyzer.html")


# ==========================================
# Logout
# ==========================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# ==========================================
# Run Application
# ==========================================

if __name__ == "__main__":

    app.run(debug=True)