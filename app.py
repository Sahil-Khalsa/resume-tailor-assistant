# app.py

import os

import streamlit as st
from dotenv import load_dotenv

from tailor import analyze_job_description, analyze_fit, generate_tailored_bullets

load_dotenv()

st.set_page_config(
    page_title="Resume Tailor Assistant",
    layout="wide",
)

st.title("🎯 JD → Resume Tailor Assistant")

st.write(
    "Paste a job description and your resume, and get a structured analysis of "
    "how well you match plus tailored bullet suggestions."
)

# Sidebar
st.sidebar.header("Settings")

model_choice = st.sidebar.selectbox(
    "Model",
    options=["gpt-4.1-mini", "gpt-4.1", "gpt-4o-mini"],
    index=0,
)

num_bullets = st.sidebar.slider(
    "Number of tailored bullets",
    min_value=2,
    max_value=8,
    value=4,
    step=1,
)

st.sidebar.markdown("---")
st.sidebar.markdown("Make sure `OPENAI_API_KEY` is set in your environment (.env).")

# Main layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Job Description")
    jd_text = st.text_area(
        "Paste the job description here",
        height=300,
        placeholder="Paste the full job description (including responsibilities, requirements, etc.)",
    )

with col2:
    st.subheader("📌 Resume Content")
    resume_text = st.text_area(
        "Paste your resume (or relevant sections)",
        height=300,
        placeholder="Paste your resume text or the most relevant experience section here.",
    )

target_role = st.text_input(
    "Target role title (optional)",
    placeholder="e.g., Software Engineer, ML Engineer, Data Scientist",
)

analyze_button = st.button("🔍 Analyze JD & Resume", type="primary")

if analyze_button:
    if not os.getenv("OPENAI_API_KEY"):
        st.error("OPENAI_API_KEY not set. Create a .env file or export it.")
    elif not jd_text.strip():
        st.warning("Please paste the job description.")
    elif not resume_text.strip():
        st.warning("Please paste your resume content.")
    else:
        with st.spinner("Analyzing job description..."):
            jd_analysis = analyze_job_description(
                jd_text=jd_text,
                model=model_choice,
            )

        with st.spinner("Comparing resume to job description..."):
            fit_analysis = analyze_fit(
                jd_text=jd_text,
                resume_text=resume_text,
                model=model_choice,
            )

        with st.spinner("Generating tailored resume bullets..."):
            bullets = generate_tailored_bullets(
                jd_text=jd_text,
                resume_text=resume_text,
                target_role=target_role if target_role.strip() else None,
                num_bullets=num_bullets,
                model=model_choice,
            )

        st.markdown("---")
        st.subheader("📌 Job Description Breakdown")
        st.markdown(jd_analysis)

        st.subheader("🧩 Match Analysis")
        st.markdown(fit_analysis)

        st.subheader("✏️ Tailored Resume Bullets")
        st.markdown(bullets)

        # Optional: combined export
        export_text = (
            "# Job Description Breakdown\n\n"
            + jd_analysis
            + "\n\n---\n\n# Match Analysis\n\n"
            + fit_analysis
            + "\n\n---\n\n# Tailored Resume Bullets\n\n"
            + bullets
        )

        st.download_button(
            "⬇️ Download Analysis (Markdown)",
            data=export_text,
            file_name="jd_resume_analysis.md",
            mime="text/markdown",
        )