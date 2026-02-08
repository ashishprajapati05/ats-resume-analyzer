def extract_sections(text):
    sections = {
        "skills": "",
        "education": "",
        "experience": "",
        "projects": ""
    }

    current_section = None

    for line in text.split("\n"):
        line = line.strip()

        if "skill" in line:
            current_section = "skills"
        elif "education" in line:
            current_section = "education"
        elif "experience" in line:
            current_section = "experience"
        elif "project" in line:
            current_section = "projects"
        elif current_section:
            sections[current_section] += line + " "

    return sections
