def generate_report(job_role, final_score, found_skills, missing_skills, ai_suggestions):
    report = []

    report.append("===== ATS RESUME ANALYSIS REPORT =====\n")

    report.append(f"Target Job Role: {job_role}")
    report.append(f"Final ATS Score: {final_score}%\n")

    if final_score >= 80:
        report.append("Status: RESUME IS ATS READY ✅\n")
    else:
        report.append("Status: NEEDS IMPROVEMENT ❌\n")

    report.append("Skills Found:")
    report.append(", ".join(found_skills) if found_skills else "None")

    report.append("\nMissing Skills:")
    report.append(", ".join(missing_skills) if missing_skills else "None")

    report.append("\nAI Suggested Improvements:")
    if ai_suggestions:
        for s in ai_suggestions:
            report.append(f"- {s}")
    else:
        report.append("No suggestions needed.")

    report.append("\n===== END OF REPORT =====")

    return "\n".join(report)
