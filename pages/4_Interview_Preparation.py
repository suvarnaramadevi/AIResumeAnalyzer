import streamlit as st

st.set_page_config(page_title="Interview Preparation")

st.title("🎯 AI Interview Preparation")

company = st.selectbox(
    "Select Company",
    [
        "Google",
        "Amazon",
        "Microsoft",
        "TCS",
        "Infosys",
        "Wipro",
        "Accenture"
    ]
)

role = st.selectbox(
    "Select Job Role",
    [
        "Data Scientist",
        "Data Analyst",
        "Machine Learning Engineer",
        "Python Developer"
    ]
)

difficulty = st.selectbox(
    "Difficulty",
    [
        "Easy",
        "Medium",
        "Hard"
    ]
)

st.subheader(f"Questions for {company} - {role}")

questions = {
    "Data Scientist": [
        "Explain Machine Learning.",
        "What is Overfitting?",
        "Explain Logistic Regression.",
        "What is Cross Validation?",
        "Difference between Bagging and Boosting?",
        "Explain Random Forest.",
        "What is Feature Engineering?",
        "Explain Precision and Recall."
    ],

    "Data Analyst": [
        "What is SQL JOIN?",
        "Explain GROUP BY.",
        "Difference between INNER and LEFT JOIN.",
        "What is Power BI?",
        "What is Data Cleaning?"
    ],

    "Machine Learning Engineer": [
        "Explain Gradient Descent.",
        "What is XGBoost?",
        "Explain Hyperparameter Tuning.",
        "What is Regularization?"
    ],

    "Python Developer": [
        "What are Decorators?",
        "Explain OOP Concepts.",
        "Difference between List and Tuple.",
        "What is Exception Handling?"
    ]
}

for q in questions[role]:
    st.write("•", q)