
import streamlit as st
from pathlib import Path

from resume_parser import extract_text
from skill_extractor import extract_skills
from database import get_connection

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("AI Resume Analyzer")
st.write("Upload your resume to find matching jobs.")

uploaded_file = st.file_uploader(
    "Upload your resume",
    type=["pdf", "docx"]
)

if uploaded_file is not None:
    if st.button("Analyze Resume"):
        temp_path = Path("uploads") / uploaded_file.name
        temp_path.parent.mkdir(parents=True, exist_ok=True)
        temp_path.write_bytes(uploaded_file.getbuffer())

        try:
            resume_text = extract_text(temp_path)
            skills = extract_skills(resume_text)

            st.subheader("Extracted Skills")
            st.write(", ".join(skills) if skills else "No skills found.")

            # Save candidate and skills in MySQL
            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO candidates
                (resume_filename, extracted_text)
                VALUES (%s, %s)
                """,
                (uploaded_file.name, resume_text)
            )
            candidate_id = cursor.lastrowid

            for skill in skills:
                cursor.execute(
                    """
                    INSERT INTO candidate_skills
                    (candidate_id, skill_name)
                    VALUES (%s, %s)
                    """,
                    (candidate_id, skill)
                )

            connection.commit()

            # Retrieve jobs from MySQL
            cursor.execute(
                """
                SELECT job_id, job_title, company_name,
                       required_skills, location
                FROM jobs
                """
            )
            jobs = cursor.fetchall()

            cursor.close()
            connection.close()

            st.success("Resume and skills saved to MySQL!")

            st.subheader("Job Matches")

            for job_id, title, company, required, location in jobs:
                required_skills = {
                    skill.strip().casefold()
                    for skill in required.split(",")
                }
                candidate_skills = {
                    skill.casefold() for skill in skills
                }

                matched = required_skills & candidate_skills
                missing = required_skills - candidate_skills
                score = (
                    len(matched) / len(required_skills) * 100
                    if required_skills else 0
                )

                with st.container(border=True):
                    st.markdown(f"### {title}")
                    st.write(f"**Company:** {company}")
                    st.write(f"**Location:** {location}")
                    st.progress(int(score))
                    st.write(f"**Skill match:** {score:.1f}%")
                    st.write(
                        "**Matched skills:** "
                        + (", ".join(sorted(matched)) if matched else "None")
                    )
                    st.write(
                        "**Missing skills:** "
                        + (", ".join(sorted(missing)) if missing else "None")
                    )

        except Exception as error:
            st.error(f"An error occurred: {error}")
