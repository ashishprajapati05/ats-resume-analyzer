def detect_experience_level(text):
    experience_keywords = [
        "experience", "worked", "company",
        "intern", "employment", "organization"
    ]

    for word in experience_keywords:
        if word in text:
            return "experienced"

    return "fresher"
