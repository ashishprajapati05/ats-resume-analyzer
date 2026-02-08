import streamlit as st
import os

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

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="ATS Resume Analyzer",
    page_icon="📄",
    layout="centered"
)

# ---------- HEADER ----------
st.markdown(
    "<h1 style='text-align: center; color:#4CAF50;'>📄 ATS Resume Analyzer</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align: center;'>Check how ATS-friendly your resume is 🚀</p>",
    unsafe_allow_html=True
)

st.divider()

# ---------- INPUTS ----------
uploaded_file = st.file_uploader(
    "📤 Upload your resume (PDF only)",
    type=["pdf"]
)

col1, col2 = st.columns(2)

with col1:
    job_role = st.selectbox(
        "💼 Select Job Role",
        list(JOB_ROLES.keys())
    )

with col2:
    company_type = st.selectbox(
        "🏢 Select Company Type",
        list(COMPANIES.keys())
    )

# ---------- PROCESS ----------
if uploaded_file:
    os.makedirs("data/resumes", exist_ok=True)
    file_path = f"data/resumes/{uploaded_file.name}"

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    if st.button("🔍 Analyze Resume"):
        with st.spinner("Analyzing resume..."):
            raw = read_resume(file_path)
            cleaned = clean_text(raw)

            found_skills = extract_skills(cleaned)
            projects = count_projects(cleaned)

            required_skills = JOB_ROLES[job_role]
            base_score, _ = calculate_ats_score(found_skills, required_skills)

            final_score = company_compatibility(
                base_score,
                projects,
                COMPANIES[company_type]
            )

            missing = []
            suggestions = []

            if final_score < 80:
                _, missing = get_improvement_suggestions(required_skills, found_skills)
                suggestions = rewrite_bullets(missing, job_role)

        # ---------- RESULTS ----------
        st.divider()
        st.subheader("📊 ATS Analysis Report")

        # SCORE CARD
        score_col1, score_col2 = st.columns(2)

        with score_col1:
            st.metric(
                label="Final ATS Score",
                value=f"{round(final_score,2)} %",
            )
            st.progress(min(int(final_score), 100))

        with score_col2:
            if final_score >= 80:
                st.success("✅ Resume is ATS Ready")
            else:
                st.error("❌ Needs Improvement")

        # SKILLS SECTION
        st.subheader("🧠 Skills Overview")

        col3, col4 = st.columns(2)

        with col3:
            st.markdown("**✅ Skills Found**")
            if found_skills:
                for skill in found_skills:
                    st.success(skill)
            else:
                st.warning("No skills detected")

        with col4:
            st.markdown("**❌ Missing Skills**")
            if missing:
                for skill in missing:
                    st.error(skill)
            else:
                st.success("No missing skills 🎉")

        # AI SUGGESTIONS
        if suggestions:
            st.subheader("🤖 AI Suggested Improvements")
            for s in suggestions:
                st.info(s)

        # FULL REPORT (OPTIONAL)
        with st.expander("📄 View Full Text Report"):
            report = generate_report(
                job_role,
                final_score,
                found_skills,
                missing,
                suggestions
            )
            st.text(report)
