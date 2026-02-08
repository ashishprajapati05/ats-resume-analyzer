def get_improvement_suggestions(required_skills, found_skills):
    missing = list(set(required_skills) - set(found_skills))

    suggestions = []

    if missing:
        suggestions.append(
            "Add these missing skills to your resume: " + ", ".join(missing)
        )

        suggestions.append(
            "If you have worked with these skills in projects or internships, "
            "mention them clearly in bullet points."
        )

        suggestions.append(
            "Use job-role specific keywords in your skills and experience sections."
        )

    return suggestions, missing
