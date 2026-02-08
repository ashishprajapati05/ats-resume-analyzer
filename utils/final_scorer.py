def final_ats_score(base_score, level, project_count):
    if level == "fresher":
        project_bonus = min(project_count * 5, 30)
        return min(base_score * 0.7 + project_bonus, 100)

    else:  # experienced
        return min(base_score * 0.9, 100)
