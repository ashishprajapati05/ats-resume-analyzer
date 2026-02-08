def company_compatibility(base_skill_score, project_count, weights):
    project_score = min(project_count * 10, 100)
    final = base_skill_score * weights["skills_w"] + project_score * weights["projects_w"]
    return round(min(final, 100), 2)
