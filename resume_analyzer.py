def analyze_resume(text):
    score = 0
    feedback = []

    keywords = ["python", "sql", "machine learning", "data analysis", "streamlit"]

    for word in keywords:
        if word.lower() in text.lower():
            score += 10

    if "experience" in text.lower():
        score += 20
    else:
        feedback.append("Add an Experience section")

    if "education" in text.lower():
        score += 20
    else:
        feedback.append("Add an Education section")

    return score, feedback
