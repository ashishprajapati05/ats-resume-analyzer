def rewrite_bullets(missing_skills, job_role):
    rewritten = []

    for skill in missing_skills:
        rewritten.append(
            f"Implemented hands-on projects using {skill} relevant to the {job_role} role."
        )

    return rewritten
