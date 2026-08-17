import re


# ==========================================
# Technical Skills
# ==========================================

SKILLS_LIST = [
    "python",
    "java",
    "c",
    "c++",
    "javascript",
    "html",
    "css",
    "sql",
    "mysql",
    "flask",
    "django",
    "react",
    "git",
    "github",
    "bootstrap"
]


# ==========================================
# Skill Detection
# ==========================================

def skill_found(skill, text):

    if skill == "c++":

        pattern = r"(?<!\w)c\+\+(?!\w)"

    else:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

    return re.search(
        pattern,
        text,
        re.IGNORECASE
    ) is not None


# ==========================================
# Resume Analysis
# ==========================================

def analyze_resume(text):

    score = 0

    results = {}

    suggestions = []

    text = text.lower()


    # ==========================================
    # Email
    # ==========================================

    email_pattern = r"[\w\.-]+@[\w\.-]+\.\w+"

    if re.search(email_pattern, text):

        results["Email"] = True

        score += 10

    else:

        results["Email"] = False

        suggestions.append(
            "Add a valid email address."
        )


    # ==========================================
    # Phone
    # ==========================================

    phone_pattern = r"\b\d{10}\b"

    if re.search(phone_pattern, text):

        results["Phone"] = True

        score += 10

    else:

        results["Phone"] = False

        suggestions.append(
            "Add a valid phone number."
        )


    # ==========================================
    # Skills
    # ==========================================

    found_skills = []

    for skill in SKILLS_LIST:

        if skill_found(skill, text):

            found_skills.append(skill)


    results["Skills"] = found_skills


    # ==========================================
    # ATS Match
    # ==========================================

    total_skills = len(SKILLS_LIST)

    matched_skills = len(found_skills)

    ats_percentage = round(
        (matched_skills / total_skills) * 100
    )

    results["ATS Match"] = ats_percentage


    if ats_percentage >= 80:

        score += 10

    elif ats_percentage >= 60:

        score += 8

    elif ats_percentage >= 40:

        score += 6

    elif ats_percentage >= 20:

        score += 4

    else:

        score += 2


    if len(found_skills) < 5:

        suggestions.append(
            "Include more technical skills."
        )


    # ==========================================
    # Missing Skills
    # ==========================================

    missing_skills = []

    for skill in SKILLS_LIST:

        if skill not in found_skills:

            missing_skills.append(skill)


    results["Missing Skills"] = missing_skills


    # ==========================================
    # Projects
    # ==========================================

    if "project" in text:

        results["Projects"] = True

        score += 10

    else:

        results["Projects"] = False

        suggestions.append(
            "Add a Projects section."
        )


    # ==========================================
    # Education
    # ==========================================

    if "education" in text:

        results["Education"] = True

        score += 10

    else:

        results["Education"] = False

        suggestions.append(
            "Add an Education section."
        )


    # ==========================================
    # Experience
    # ==========================================

    if "experience" in text:

        results["Experience"] = True

        score += 10

    else:

        results["Experience"] = False

        suggestions.append(
            "Add an Experience section."
        )


    # ==========================================
    # GitHub
    # ==========================================

    if "github" in text:

        results["GitHub"] = True

        score += 10

    else:

        results["GitHub"] = False

        suggestions.append(
            "Add your GitHub profile."
        )


    # ==========================================
    # LinkedIn
    # ==========================================

    if "linkedin" in text:

        results["LinkedIn"] = True

        score += 10

    else:

        results["LinkedIn"] = False

        suggestions.append(
            "Add your LinkedIn profile."
        )


    # ==========================================
    # Resume Length
    # ==========================================

    word_count = len(text.split())

    results["Word Count"] = word_count


    if 300 <= word_count <= 700:

        score += 10

    elif word_count < 300:

        suggestions.append(
            "Resume is too short. Add more details."
        )

    else:

        suggestions.append(
            "Resume is quite long. Consider keeping it concise."
        )


    # ==========================================
    # Achievements
    # ==========================================

    achievement_words = [
        "developed",
        "created",
        "implemented",
        "improved",
        "designed",
        "built"
    ]


    achievement_found = any(
        word in text
        for word in achievement_words
    )


    results["Achievements"] = achievement_found


    if achievement_found:

        score += 10

    else:

        suggestions.append(
            "Include measurable achievements in your projects."
        )


    return score, results, suggestions


# ==========================================
# Job Description Matching
# ==========================================

def compare_with_job_description(
    found_skills,
    job_description
):

    matched = []

    missing = []


    for skill in SKILLS_LIST:

        if skill_found(skill, job_description):

            if skill in found_skills:

                matched.append(skill)

            else:

                missing.append(skill)


    total_required = len(matched) + len(missing)


    if total_required > 0:

        match_percentage = round(
            (len(matched) / total_required) * 100
        )

    else:

        match_percentage = 0


    return matched, missing, match_percentage


# ==========================================
# Resume Status
# ==========================================

def get_resume_status(score):

    if score >= 80:

        return "Excellent"

    elif score >= 60:

        return "Good"

    elif score >= 40:

        return "Average"

    else:

        return "Needs Improvement"