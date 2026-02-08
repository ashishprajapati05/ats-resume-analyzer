from parser.resume_reader import read_resume
from utils.text_cleaner import clean_text
from utils.skills_extractor import extract_skills
from utils.ats_scorer import calculate_ats_score
from utils.improvement_engine import get_improvement_suggestions
from utils.project_counter import count_projects
from utils.company_scorer import company_compatibility
from utils.ai_rewriter import rewrite_bullets
from utils.report_generator import generate_report
from data.job_roles import JOB_ROLES
from data.companies import COMPANIES

# Read resume
raw = read_resume("data/resumes/my_resume.pdf")
cleaned = clean_text(raw)

# Extract data
found_skills = extract_skills(cleaned)
projects = count_projects(cleaned)

job_role = "backend_developer"
required_skills = JOB_ROLES[job_role]

base_score, _ = calculate_ats_score(found_skills, required_skills)

# Enterprise-style final score
final_score = company_compatibility(
    base_score,
    projects,
    COMPANIES["enterprise"]
)

ai_suggestions = []
missing_skills = []

if final_score < 80:
    _, missing_skills = get_improvement_suggestions(required_skills, found_skills)
    ai_suggestions = rewrite_bullets(missing_skills, job_role)

# Generate final report
report = generate_report(
    job_role,
    final_score,
    found_skills,
    missing_skills,
    ai_suggestions
)

print(report)
