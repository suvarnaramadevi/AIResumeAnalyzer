import streamlit as st

st.set_page_config(page_title="Portfolio Generator", layout="wide")

st.title("🌐 AI Portfolio Generator")

col1, col2 = st.columns([1,1])

with col1:

    photo = st.file_uploader(
        "Upload Profile Photo",
        type=["jpg","jpeg","png"]
    )

    name = st.text_input("Full Name")
    headline = st.text_input("Professional Headline")

    about = st.text_area("About Me")

    skills = st.text_area("Skills")

    education = st.text_area("Education")

    experience = st.text_area("Experience")

    projects = st.text_area("Projects")

    certifications = st.text_area("Certifications")

    github = st.text_input("GitHub URL")

    linkedin = st.text_input("LinkedIn URL")

with col2:

    st.header("📋 Portfolio Preview")

    if photo:
        st.image(photo, width=200)

    st.markdown(f"# {name}")

    st.markdown(f"### {headline}")

    st.markdown("## About")
    st.write(about)

    st.markdown("## Skills")
    st.write(skills)

    st.markdown("## Education")
    st.write(education)

    st.markdown("## Experience")
    st.write(experience)

    st.markdown("## Projects")
    st.write(projects)

    st.markdown("## Certifications")
    st.write(certifications)

    st.markdown("## Links")
    st.write("GitHub:", github)
    st.write("LinkedIn:", linkedin)

portfolio_data = f"""
Name: {name}

Headline: {headline}

About:
{about}

Skills:
{skills}

Education:
{education}

Experience:
{experience}

Projects:
{projects}

Certifications:
{certifications}

GitHub:
{github}

LinkedIn:
{linkedin}
"""

st.download_button(
    "⬇ Download Portfolio Data",
    portfolio_data,
    file_name="portfolio.txt"
)