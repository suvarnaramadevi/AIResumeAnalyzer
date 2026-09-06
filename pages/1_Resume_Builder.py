import streamlit as st
import os

# =========================================================
# PAGE SETTINGS
# =========================================================

st.set_page_config(
    page_title="AI Resume Builder",
    page_icon="📄",
    layout="wide"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 700;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    font-size: 17px;
    margin-bottom: 25px;
}

.preview-box {
    background: white;
    border: 1px solid #d9d9d9;
    border-radius: 12px;
    padding: 30px;
    min-height: 800px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.08);
}

.resume-name {
    font-size: 34px;
    font-weight: 700;
}

.resume-headline {
    font-size: 17px;
    margin-bottom: 12px;
}

.resume-section {
    font-size: 19px;
    font-weight: 700;
    border-bottom: 2px solid #444;
    padding-bottom: 5px;
    margin-top: 20px;
    margin-bottom: 8px;
}

.small-text {
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# TITLE
# =========================================================

st.markdown(
    '<div class="main-title">🚀 AI Resume Builder</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Create a professional and ATS-friendly resume'
    '</div>',
    unsafe_allow_html=True
)

# =========================================================
# RESUME PREFERENCES
# =========================================================

st.subheader("📌 Resume Preferences")

pref1, pref2 = st.columns(2)

with pref1:
    resume_type = st.selectbox(
        "Select Resume Type",
        [
            "College Placement Resume",
            "Internship Resume",
            "Off-Campus Job Resume",
            "Experienced Professional Resume"
        ]
    )

with pref2:
    template = st.selectbox(
        "Choose Template",
        [
            "Classic Template",
            "Modern Template",
            "Corporate Template"
        ]
    )

# =========================================================
# SINGLE FILE UPLOAD
# =========================================================

st.subheader("📂 Upload / Import Resume or File")

uploaded_file = st.file_uploader(
    "Upload your file",
    type=None,
    accept_multiple_files=False,
    help=(
        "All file types are allowed. "
        "PDF, DOC, DOCX, TXT, JPG, JPEG, PNG and other files."
    )
)

# =========================================================
# HANDLE UPLOADED FILE
# =========================================================

uploaded_photo = None

if uploaded_file:

    file_name = uploaded_file.name
    file_extension = os.path.splitext(file_name)[1].lower()

    st.success(
        f"✅ File uploaded successfully: {file_name}"
    )

    st.caption(
        f"File type: {file_extension if file_extension else 'Unknown'} "
        f"| Size: {uploaded_file.size / 1024:.1f} KB"
    )

    # If image, use it as profile photo
    if file_extension in [".jpg", ".jpeg", ".png", ".webp"]:

        uploaded_photo = uploaded_file

        st.info(
            "🖼️ Image detected. This image will be used as your profile photo."
        )

    else:

        st.info(
            "📄 Resume/document detected. "
            "You can enter or edit your information below."
        )

# =========================================================
# TWO COLUMN LAYOUT
# =========================================================

left, right = st.columns([1, 1])

# =========================================================
# LEFT SIDE
# =========================================================

with left:

    # -----------------------------------------------------
    # PERSONAL INFORMATION
    # -----------------------------------------------------

    st.subheader("👤 Personal Information")

    name = st.text_input(
        "Full Name",
        placeholder="Bongu Suvarna Rama Devi"
    )

    headline = st.text_input(
        "Professional Headline",
        placeholder="Data Science Student | Python | Machine Learning"
    )

    email = st.text_input(
        "Email",
        placeholder="example@gmail.com"
    )

    phone = st.text_input(
        "Phone Number",
        placeholder="9876543210"
    )

    location = st.text_input(
        "Location",
        placeholder="Kakinada, Andhra Pradesh"
    )

    linkedin = st.text_input(
        "LinkedIn URL",
        placeholder="https://www.linkedin.com/"
    )

    github = st.text_input(
        "GitHub URL",
        placeholder="https://github.com/"
    )

    hackerrank = st.text_input(
        "HackerRank URL",
        placeholder="https://www.hackerrank.com/"
    )

    website = st.text_input(
        "Personal Website",
        placeholder="https://yourwebsite.com"
    )

    # -----------------------------------------------------
    # PROFESSIONAL SUMMARY
    # -----------------------------------------------------

    st.subheader("📝 Professional Summary")

    summary = st.text_area(
        "Career Objective / About Me",
        placeholder=(
            "Motivated Computer Science student with knowledge "
            "of Python, SQL, Data Science and Machine Learning..."
        ),
        height=120
    )

    # -----------------------------------------------------
    # SKILLS
    # -----------------------------------------------------

    st.subheader("🛠 Skills")

    skills = st.text_area(
        "Enter Skills",
        placeholder=(
            "Python, SQL, Machine Learning, HTML, CSS, "
            "Pandas, NumPy, AWS, Power BI, Tableau"
        ),
        height=100
    )

    # -----------------------------------------------------
    # EDUCATION
    # -----------------------------------------------------

    st.subheader("🎓 Education")

    education = st.text_area(
        "Education Details",
        placeholder=(
            "B.Tech CSE (Data Science) - Pragati Engineering College\n"
            "CGPA: 7.43\n\n"
            "Intermediate - MPC\n"
            "Percentage: 75%"
        ),
        height=140
    )

    # -----------------------------------------------------
    # EXPERIENCE
    # -----------------------------------------------------

    st.subheader("💼 Internships / Experience")

    experience = st.text_area(
        "Experience Details",
        placeholder=(
            "AWS Cloud Virtual Internship\n"
            "AWS Data Engineering Training\n"
            "1M1B Green Internship"
        ),
        height=140
    )

    # -----------------------------------------------------
    # PROJECTS
    # -----------------------------------------------------

    st.subheader("🚀 Projects")

    projects = st.text_area(
        "Projects",
        placeholder=(
            "Motion Detection System for Home Security\n"
            "Trash2Treasure - Waste Collection & Recycling App"
        ),
        height=140
    )

    # -----------------------------------------------------
    # CERTIFICATIONS
    # -----------------------------------------------------

    st.subheader("📜 Certifications")

    certifications = st.text_area(
        "Certifications",
        placeholder=(
            "Data Science Using Python\n"
            "Google Data Analytics\n"
            "AI Skills Passport\n"
            "NPTEL Certification"
        ),
        height=120
    )

    # -----------------------------------------------------
    # ACHIEVEMENTS
    # -----------------------------------------------------

    st.subheader("🏆 Achievements")

    achievements = st.text_area(
        "Achievements",
        placeholder="Awards, hackathons, academic achievements...",
        height=100
    )

    # -----------------------------------------------------
    # LANGUAGES
    # -----------------------------------------------------

    st.subheader("🌍 Languages Known")

    languages = st.text_area(
        "Languages",
        placeholder="English, Telugu, Hindi",
        height=80
    )

    # -----------------------------------------------------
    # EXTRACURRICULAR
    # -----------------------------------------------------

    st.subheader("🎯 Extracurricular Activities")

    extracurricular = st.text_area(
        "Activities",
        placeholder=(
            "Dance\n"
            "ML Workshop\n"
            "Technical Workshops\n"
            "College Events"
        ),
        height=100
    )

# =========================================================
# RIGHT SIDE - LIVE PREVIEW
# =========================================================

with right:

    st.subheader("📄 Live Resume Preview")

    st.markdown(
        '<div class="preview-box">',
        unsafe_allow_html=True
    )

    # -----------------------------------------------------
    # PROFILE IMAGE
    # -----------------------------------------------------

    if uploaded_photo:

        st.image(
            uploaded_photo,
            width=120
        )

    # -----------------------------------------------------
    # NAME
    # -----------------------------------------------------

    display_name = name if name else "Your Name"

    st.markdown(
        f'<div class="resume-name">{display_name}</div>',
        unsafe_allow_html=True
    )

    # -----------------------------------------------------
    # HEADLINE
    # -----------------------------------------------------

    display_headline = (
        headline
        if headline
        else "Professional Headline"
    )

    st.markdown(
        f'<div class="resume-headline">'
        f'{display_headline}'
        f'</div>',
        unsafe_allow_html=True
    )

    # -----------------------------------------------------
    # CONTACT
    # -----------------------------------------------------

    contact_parts = []

    if email:
        contact_parts.append(f"📧 {email}")

    if phone:
        contact_parts.append(f"📱 {phone}")

    if location:
        contact_parts.append(f"📍 {location}")

    if contact_parts:
        st.write(" | ".join(contact_parts))
    else:
        st.write("📧 email@example.com | 📱 Phone | 📍 Location")

    # -----------------------------------------------------
    # LINKS
    # -----------------------------------------------------

    if linkedin:
        st.write("🔗 LinkedIn:", linkedin)

    if github:
        st.write("💻 GitHub:", github)

    if hackerrank:
        st.write("🏆 HackerRank:", hackerrank)

    if website:
        st.write("🌐 Website:", website)

    # -----------------------------------------------------
    # PROFILE
    # -----------------------------------------------------

    if summary:

        st.markdown(
            '<div class="resume-section">PROFILE</div>',
            unsafe_allow_html=True
        )

        st.write(summary)

    # -----------------------------------------------------
    # SKILLS
    # -----------------------------------------------------

    if skills:

        st.markdown(
            '<div class="resume-section">SKILLS</div>',
            unsafe_allow_html=True
        )

        st.write(skills)

    # -----------------------------------------------------
    # EDUCATION
    # -----------------------------------------------------

    if education:

        st.markdown(
            '<div class="resume-section">EDUCATION</div>',
            unsafe_allow_html=True
        )

        st.write(education)

    # -----------------------------------------------------
    # EXPERIENCE
    # -----------------------------------------------------

    if experience:

        st.markdown(
            '<div class="resume-section">EXPERIENCE</div>',
            unsafe_allow_html=True
        )

        st.write(experience)

    # -----------------------------------------------------
    # PROJECTS
    # -----------------------------------------------------

    if projects:

        st.markdown(
            '<div class="resume-section">PROJECTS</div>',
            unsafe_allow_html=True
        )

        st.write(projects)

    # -----------------------------------------------------
    # CERTIFICATIONS
    # -----------------------------------------------------

    if certifications:

        st.markdown(
            '<div class="resume-section">CERTIFICATIONS</div>',
            unsafe_allow_html=True
        )

        st.write(certifications)

    # -----------------------------------------------------
    # ACHIEVEMENTS
    # -----------------------------------------------------

    if achievements:

        st.markdown(
            '<div class="resume-section">ACHIEVEMENTS</div>',
            unsafe_allow_html=True
        )

        st.write(achievements)

    # -----------------------------------------------------
    # LANGUAGES
    # -----------------------------------------------------

    if languages:

        st.markdown(
            '<div class="resume-section">LANGUAGES</div>',
            unsafe_allow_html=True
        )

        st.write(languages)

    # -----------------------------------------------------
    # EXTRACURRICULAR
    # -----------------------------------------------------

    if extracurricular:

        st.markdown(
            '<div class="resume-section">'
            'EXTRACURRICULAR ACTIVITIES'
            '</div>',
            unsafe_allow_html=True
        )

        st.write(extracurricular)

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )

# =========================================================
# RESUME INFORMATION DOWNLOAD
# =========================================================

st.divider()

st.subheader("📥 Download Resume Information")

resume_data = f"""
==================================================
                 AI RESUME BUILDER
==================================================

RESUME TYPE:
{resume_type}

TEMPLATE:
{template}

--------------------------------------------------
PERSONAL INFORMATION
--------------------------------------------------

Name:
{name}

Professional Headline:
{headline}

Email:
{email}

Phone:
{phone}

Location:
{location}

LinkedIn:
{linkedin}

GitHub:
{github}

HackerRank:
{hackerrank}

Website:
{website}

--------------------------------------------------
PROFESSIONAL SUMMARY
--------------------------------------------------

{summary}

--------------------------------------------------
SKILLS
--------------------------------------------------

{skills}

--------------------------------------------------
EDUCATION
--------------------------------------------------

{education}

--------------------------------------------------
INTERNSHIPS / EXPERIENCE
--------------------------------------------------

{experience}

--------------------------------------------------
PROJECTS
--------------------------------------------------

{projects}

--------------------------------------------------
CERTIFICATIONS
--------------------------------------------------

{certifications}

--------------------------------------------------
ACHIEVEMENTS
--------------------------------------------------

{achievements}

--------------------------------------------------
LANGUAGES
--------------------------------------------------

{languages}

--------------------------------------------------
EXTRACURRICULAR ACTIVITIES
--------------------------------------------------

{extracurricular}

==================================================
"""

st.download_button(
    label="⬇️ Download Resume Information",
    data=resume_data,
    file_name="My_Resume_Data.txt",
    mime="text/plain"
)

# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "🚀 AI Resume Builder • Build • Preview • Customize"
)