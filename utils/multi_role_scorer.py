from utils.ats_scorer import calculate_ats_score

def score_multiple_roles(found_skills, job_roles):
    results = {}

    for role, required_skills in job_roles.items():
        score, matched = calculate_ats_score(found_skills, required_skills)
        results[role] = {
            "score": score,
            "matched_skills": matched,
            "required_skills": required_skills
        }

    return results
