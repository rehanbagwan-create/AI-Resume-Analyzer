import streamlit as st

from pdf_utils import extract_text_from_pdf
from skills import extract_skills

st.title("AI Resume Analyzer")

resume = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description"
)

if st.button("Analyze"):

    resume_text = extract_text_from_pdf(resume)

    resume_skills = extract_skills(resume_text)

    job_skills = extract_skills(job_description)

    matched = []

    missing = []

    for skill in job_skills:

        if skill in resume_skills:
            matched.append(skill)

        else:
            missing.append(skill)

    score = (len(matched) / len(job_skills)) * 100

    st.success("Analysis Completed")

    st.write("### ATS Score")
    st.write(score)

    st.write("### Resume Skills")
    st.write(resume_skills)

    st.write("### Matched Skills")
    st.write(matched)

    st.write("### Missing Skills")
    st.write(missing)