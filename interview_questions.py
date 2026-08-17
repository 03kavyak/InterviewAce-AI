def generate_questions(text):

    questions = []

    text = text.lower()


    # ==========================================
    # Python
    # ==========================================

    if "python" in text:

        questions.extend([
            "What are Python decorators?",
            "Explain the difference between a list and a tuple.",
            "What are generators in Python?",
            "Explain Object-Oriented Programming (OOP) concepts in Python."
        ])


    # ==========================================
    # Flask
    # ==========================================

    if "flask" in text:

        questions.extend([
            "What is Flask?",
            "Explain Flask routing.",
            "What is Jinja2?",
            "How do sessions work in Flask?"
        ])


    # ==========================================
    # SQL
    # ==========================================

    if "sql" in text:

        questions.extend([
            "What is a Primary Key?",
            "What is the difference between WHERE and HAVING?",
            "Explain SQL JOINs.",
            "What is Normalization?"
        ])


    # ==========================================
    # HTML
    # ==========================================

    if "html" in text:

        questions.extend([
            "What is the difference between <div> and <span>?",
            "What is Semantic HTML?",
            "What is the DOM?"
        ])


    # ==========================================
    # CSS
    # ==========================================

    if "css" in text:

        questions.extend([
            "What is the difference between Flexbox and Grid?",
            "What is CSS specificity?",
            "Explain relative and absolute positioning."
        ])


    # ==========================================
    # Projects
    # ==========================================

    if "project" in text:

        questions.extend([
            "Explain your project.",
            "What problem does your project solve?",
            "What challenges did you face?",
            "What improvements would you make?"
        ])


    # ==========================================
    # General HR Questions
    # ==========================================

    questions.extend([
        "Tell me about yourself.",
        "Why should we hire you?",
        "What are your strengths?",
        "Where do you see yourself in 5 years?"
    ])


    # ==========================================
    # Additional Questions
    # ==========================================

    if len(questions) < 10:

        questions.extend([
            "Explain the SDLC.",
            "What is version control?",
            "What is Git?"
        ])


    # Remove duplicates while preserving order

    questions = list(
        dict.fromkeys(questions)
    )


    return questions