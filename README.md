# InterviewAce AI

InterviewAce AI is a Flask-based interview preparation platform designed to help students prepare for placements through resume analysis, ATS evaluation, job matching, and resume-based interview questions.

## Features

### 📄 Resume Analyzer

- Upload a PDF resume
- Extract resume text automatically
- Analyze resume structure
- Calculate an ATS-based score
- Identify technical skills
- Identify missing skills
- Provide improvement suggestions

### 🎯 Job Description Matching

- Enter a job description
- Compare required skills with the skills found in the resume
- Display matched skills
- Display missing skills
- Calculate job match percentage

### 🤖 Interview Question Generator

Generates interview questions based on technologies and information detected in the uploaded resume.

Questions can be generated for areas such as:

- Python
- Flask
- SQL
- HTML
- CSS
- Projects
- General HR

### 👤 User Authentication

- User registration
- Secure password hashing
- Login
- Session-based authentication
- Logout

### 📊 Dashboard

Provides a simple interface to access the available interview preparation features.

---

## Tech Stack

### Frontend

- HTML
- CSS
- Jinja2

### Backend

- Python
- Flask

### Database

- SQLite
- Flask-SQLAlchemy

### Libraries

- PyPDF2
- Werkzeug

---

## Project Structure

```text
InterviewAce-AI/
│
├── app.py
├── config.py
├── models.py
├── resume_analyzer.py
├── interview_questions.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── resume_analyzer.html
│   ├── resume_result.html
│   └── components/
│
└── static/
    ├── css/
    └── images/
```
