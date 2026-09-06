import streamlit as st
import pdfplumber

st.set_page_config(
    page_title="Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload your Resume",
    type=["pdf"]
)

if uploaded_file:

    text = ""

    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text

    st.subheader("📄 Resume Content")
    st.write(text)

    try:
        with open("skills.txt", "r") as file:
            skills = file.read().splitlines()
    except:
        skills = []

    found_skills = []

    for skill in skills:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    st.subheader("✅ Detected Skills")

    if found_skills:
        for skill in found_skills:
            st.write("✔", skill)
    else:
        st.write("No skills detected")

    total_skills = len(skills)
    matched_skills = len(found_skills)

    if total_skills > 0:
        score = (matched_skills / total_skills) * 100
    else:
        score = 0

    st.subheader("📊 ATS Score")
    st.write(f"{score:.2f} / 100")

    st.subheader("📈 Skill Match %")
    st.write(f"{score:.2f}%")

    missing_skills = list(set(skills) - set(found_skills))

    st.subheader("❌ Missing Skills")

    if missing_skills:
        for skill in missing_skills:
            st.write("•", skill)
    else:
        st.write("No missing skills 🎉")