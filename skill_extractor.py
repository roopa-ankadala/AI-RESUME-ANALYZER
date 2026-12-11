
import re

SKILLS = [
    "Python",
    "SQL",
    "MySQL",
    "NumPy",
    "Pandas",
    "Matplotlib",
    "Seaborn",
    "Scikit-learn",
    "Streamlit",
    "Power BI",
    "GitHub",
    "Cursor",
    "Machine Learning",
    "Data Analysis",
    "Linear Regression",
    "Random Forest"
]


def extract_skills(text):
    found_skills = []

    for skill in SKILLS:
        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


if __name__ == "__main__":
    from resume_parser import extract_text

    path = input("Enter resume file path: ").strip().strip('"')
    text = extract_text(path)

    skills = extract_skills(text)

    print("\n--- Extracted Skills ---")
    for skill in skills:
        print(skill)
