
import streamlit as st
import pdfplumber
import io
import json
import re
from google import genai

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer - RD",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer - RD")

st.write(
    "Upload your resume, enter any job role, and let AI "
    "identify your matching and missing skills."
)

# --------------------------------------------------
# SUGGESTED JOB ROLES
# --------------------------------------------------

JOB_SUGGESTIONS = [
    "Python Developer",
    "Data Analyst",
    "Data Scientist",
    "Machine Learning Engineer",
    "Web Developer",
    "Java Developer",
    "Cloud Engineer",
    "SAP ABAP Developer",
    "Software Engineer",
    "Business Analyst",
    "Prompt Engineer"
]

# --------------------------------------------------
# GET GEMINI API KEY
# --------------------------------------------------

def get_api_key():

    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return None


# --------------------------------------------------
# AI ANALYSIS
# --------------------------------------------------

def analyze_resume_with_ai(resume_text, job_role, api_key):

    client = genai.Client(api_key=api_key)

    prompt = f"""
You are an expert technical recruiter and resume analyst.

The candidate wants to apply for this job:

JOB ROLE: {job_role}

Analyze this job title even if it is uncommon or not
included in a predefined list.

RESUME CONTENT:
{resume_text[:25000]}

Your tasks:

1. Understand the exact job role entered by the user.
2. Identify 10 to 15 relevant skills required for this role.
3. Identify skills that are clearly supported by the resume.
4. Identify skills that are not found in the resume.
5. Do not claim that the candidate has a skill without
   evidence in the resume.
6. Give practical recommendations to improve the resume.
7. Keep the skills relevant to the exact job role.

Return the result as valid JSON with these fields:

{{
    "role_summary": "Description of the job role",
    "required_skills": ["Skill 1", "Skill 2"],
    "matched_skills": ["Skill found in resume"],
    "missing_skills": ["Skill not found in resume"],
    "recommendations": ["Recommendation 1", "Recommendation 2"]
}}

Return JSON only. Do not add Markdown code fences.
"""

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)


# --------------------------------------------------
# UPLOAD RESUME
# --------------------------------------------------

st.subheader("📤 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload your resume",
    type=["pdf"]
)

if uploaded_file:

    st.success("Resume uploaded successfully!")

    # --------------------------------------------------
    # JOB ROLE INPUT
    # --------------------------------------------------

    st.subheader("💼 Enter Your Target Job Role")

    st.write(
        "You can type ANY job title. "
        "You are not restricted to the suggested roles."
    )

    # Free-text input: accepts any job title
    typed_role = st.text_input(
        "What job role are you looking for?",
        placeholder="Example: Prompt Engineer, SAP FICO Consultant...",
        key="typed_job_role"
    )

    st.caption("Or choose a suggested job role below:")

    suggested_role = st.selectbox(
        "Suggested job roles (optional)",
        ["-- Choose a suggestion --"] + JOB_SUGGESTIONS
    )

    # Typed role always takes priority over the suggestion
    if typed_role.strip():

        final_role = typed_role.strip()

    elif suggested_role != "-- Choose a suggestion --":

        final_role = suggested_role

    else:

        final_role = ""

    if final_role:

        st.info(f"Selected job role: **{final_role}**")

    # --------------------------------------------------
    # ANALYZE BUTTON
    # --------------------------------------------------

    if st.button(
        "🤖 Analyze My Resume",
        type="primary",
        use_container_width=True
    ):

        if not final_role:

            st.warning(
                "Please type a job role or select a suggestion."
            )

            st.stop()

        api_key = get_api_key()

        if not api_key:

            st.error(
                "Gemini API key is missing. "
                "Please configure GEMINI_API_KEY in "
                "your Streamlit secrets."
            )

            st.stop()

        # --------------------------------------------------
        # EXTRACT RESUME TEXT
        # --------------------------------------------------

        resume_text = ""

        try:

            pdf_bytes = io.BytesIO(
                uploaded_file.getvalue()
            )

            with pdfplumber.open(pdf_bytes) as pdf:

                for page in pdf.pages:

                    page_text = page.extract_text()

                    if page_text:
                        resume_text += page_text + "\n"

        except Exception as error:

            st.error(f"PDF reading error: {error}")

            st.stop()

        if not resume_text.strip():

            st.error(
                "No readable text found in this PDF. "
                "Please upload a text-based PDF. "
                "Scanned resumes may require OCR."
            )

            st.stop()

        # --------------------------------------------------
        # SEND TO GEMINI AI
        # --------------------------------------------------

        try:

            with st.spinner(
                f"AI is identifying skills for {final_role}..."
            ):

                result = analyze_resume_with_ai(
                    resume_text,
                    final_role,
                    api_key
                )

            # --------------------------------------------------
            # GET AI RESULTS
            # --------------------------------------------------

            required_skills = result.get(
                "required_skills", []
            )

            matched_skills = result.get(
                "matched_skills", []
            )

            missing_skills = result.get(
                "missing_skills", []
            )

            recommendations = result.get(
                "recommendations", []
            )

            # Normalize and remove duplicate skills
            required_skills = list(dict.fromkeys(
                str(skill).strip()
                for skill in required_skills
                if str(skill).strip()
            ))

            matched_skills = list(dict.fromkeys(
                str(skill).strip()
                for skill in matched_skills
                if str(skill).strip()
            ))

            missing_skills = list(dict.fromkeys(
                str(skill).strip()
                for skill in missing_skills
                if str(skill).strip()
            ))

            # Keep results within the required skill list
            required_lookup = {
                skill.casefold(): skill
                for skill in required_skills
            }

            matched_skills = [
                required_lookup[skill.casefold()]
                for skill in matched_skills
                if skill.casefold() in required_lookup
            ]

            matched_lookup = {
                skill.casefold()
                for skill in matched_skills
            }

            # Determine missing skills from remaining requirements
            missing_skills = [
                skill for skill in required_skills
                if skill.casefold() not in matched_lookup
            ]

            # --------------------------------------------------
            # MATCH SCORE
            # --------------------------------------------------

            total_skills = len(required_skills)

            matched_count = len(matched_skills)

            score = (
                matched_count / total_skills * 100
                if total_skills > 0
                else 0
            )

            # --------------------------------------------------
            # DISPLAY RESULTS
            # --------------------------------------------------

            st.divider()

            st.header("📊 Resume Analysis Results")

            st.subheader("💼 Your Target Job Role")

            st.write(f"**{final_role}**")

            st.write(
                result.get("role_summary", "")
            )

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Resume Match",
                    f"{score:.1f}%"
                )

            with col2:

                st.metric(
                    "Matched Skills",
                    len(matched_skills)
                )

            with col3:

                st.metric(
                    "Missing Skills",
                    len(missing_skills)
                )

            st.progress(score / 100)

            # --------------------------------------------------
            # REQUIRED SKILLS
            # --------------------------------------------------

            with st.expander(
                "📋 View Skills Required for This Job"
            ):

                for skill in required_skills:
                    st.write("•", skill)

            # --------------------------------------------------
            # MATCHED SKILLS
            # --------------------------------------------------

            st.subheader("✅ Matched Skills")

            if matched_skills:

                for skill in matched_skills:
                    st.write("✔️", skill)

            else:

                st.write("No matching skills identified.")

            # --------------------------------------------------
            # MISSING SKILLS
            # --------------------------------------------------

            st.subheader("❌ Missing Skills")

            if missing_skills:

                for skill in missing_skills:
                    st.write("•", skill)

            else:

                st.success(
                    "All identified required skills matched!"
                )

            # --------------------------------------------------
            # RECOMMENDATIONS
            # --------------------------------------------------

            st.subheader("💡 AI Recommendations")

            for recommendation in recommendations:

                st.write("📌", recommendation)

            # --------------------------------------------------
            # RESUME CONTENT
            # --------------------------------------------------

            with st.expander(
                "📄 View Extracted Resume Content"
            ):

                st.text(resume_text)

            st.caption(
                "The match percentage is based on the skills "
                "identified by AI. It is an indicative score, "
                "not an official ATS score or a guarantee of selection."
            )

        except json.JSONDecodeError:

            st.error(
                "AI returned an invalid response. "
                "Please try again."
            )

        except Exception as error:

            st.error(
                f"Unable to analyze your resume: {error}"
            )

else:

    st.info(
        "Upload your resume PDF to begin."
    )
