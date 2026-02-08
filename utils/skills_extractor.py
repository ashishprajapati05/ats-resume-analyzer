def extract_skills(text):
    skills_db = [
        "python", "java", "c", "c++", "sql",
        "html", "css", "javascript",
        "react", "node", "django", "flask",
        "git", "github", "linux"
    ]

    found = []
    for skill in skills_db:
        if skill in text:
            found.append(skill)

    return found
