import streamlit as st
import pandas as pd
import joblib

# Load model files
model = joblib.load("credit_scoring_model.pkl")
scaler = joblib.load("credit_scaler.pkl")
label_encoders = joblib.load("label_encoders.pkl")

# Page configuration
st.set_page_config(
    page_title="Credit Scoring Model",
    page_icon="💳",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #0e1117;
}

.header-box {
    background: linear-gradient(135deg, #1f4e79, #2e8b57);
    padding: 35px;
    border-radius: 22px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
}

.header-box h1 {
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 10px;
}

.header-box p {
    font-size: 17px;
    margin-bottom: 0;
}

.warning-box {
    background-color: #3f3f1f;
    padding: 15px 18px;
    border-radius: 14px;
    color: #fef3c7;
    border-left: 6px solid #facc15;
    margin-bottom: 22px;
    font-size: 15px;
}

.step-box {
    background-color: #111827;
    padding: 18px;
    border-radius: 16px;
    border: 1px solid #374151;
    margin-bottom: 22px;
    text-align: center;
}

.step-title {
    font-size: 20px;
    font-weight: 700;
    color: #f9fafb;
}

.form-card {
    background-color: #111827;
    padding: 30px;
    border-radius: 22px;
    border: 1px solid #374151;
    margin-bottom: 22px;
}

.result-success {
    background-color: #064e3b;
    padding: 30px;
    border-radius: 22px;
    color: #d1fae5;
    border-left: 8px solid #10b981;
    margin-top: 22px;
}

.result-danger {
    background-color: #7f1d1d;
    padding: 30px;
    border-radius: 22px;
    color: #fee2e2;
    border-left: 8px solid #ef4444;
    margin-top: 22px;
}

.footer {
    text-align: center;
    color: #9ca3af;
    margin-top: 40px;
    font-size: 14px;
}

.stButton > button {
    height: 50px;
    font-size: 17px;
    font-weight: 700;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "page" not in st.session_state:
    st.session_state.page = 1

# Default values
defaults = {
    "person_age": 30,
    "person_income": 50000,
    "person_home_ownership": "RENT",
    "person_emp_length": 5.0,
    "cb_person_default_on_file": "N",
    "cb_person_cred_hist_length": 5,
    "loan_intent": "EDUCATION",
    "loan_grade": "A",
    "loan_amnt": 10000,
    "loan_int_rate": 12.0,
    "loan_percent_income": 0.2
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# Header
st.markdown("""
<div class="header-box">
    <h1>💳 Credit Scoring Model</h1>
    <p>Machine Learning based credit risk prediction system</p>
</div>
""", unsafe_allow_html=True)

# Warning
st.markdown("""
<div class="warning-box">
    ⚠️ This project is for educational purposes only and should not be used for real financial decisions.
</div>
""", unsafe_allow_html=True)

# Progress section
progress_value = st.session_state.page / 3
st.progress(progress_value)

st.markdown(f"""
<div class="step-box">
    <div class="step-title">Step {st.session_state.page} of 3</div>
</div>
""", unsafe_allow_html=True)

# Page 1: Applicant Information
if st.session_state.page == 1:
    st.markdown("## 👤 Applicant Information")
    st.write("Enter the applicant's personal and employment details.")

    st.markdown('<div class="form-card">', unsafe_allow_html=True)

    st.session_state.person_age = st.number_input(
        "Person Age",
        min_value=18,
        max_value=100,
        value=st.session_state.person_age
    )

    st.session_state.person_income = st.number_input(
        "Annual Income",
        min_value=1000,
        max_value=10000000,
        value=st.session_state.person_income
    )

    st.session_state.person_home_ownership = st.selectbox(
        "Home Ownership",
        ["RENT", "OWN", "MORTGAGE", "OTHER"],
        index=["RENT", "OWN", "MORTGAGE", "OTHER"].index(st.session_state.person_home_ownership)
    )

    st.session_state.person_emp_length = st.number_input(
        "Employment Length (Years)",
        min_value=0.0,
        max_value=60.0,
        value=st.session_state.person_emp_length
    )

    st.session_state.cb_person_default_on_file = st.selectbox(
        "Previous Default on File",
        ["N", "Y"],
        index=["N", "Y"].index(st.session_state.cb_person_default_on_file)
    )

    st.session_state.cb_person_cred_hist_length = st.number_input(
        "Credit History Length",
        min_value=0,
        max_value=100,
        value=st.session_state.cb_person_cred_hist_length
    )

    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("Next: Loan Information ➡️", use_container_width=True):
        st.session_state.page = 2
        st.rerun()

# Page 2: Loan Information
elif st.session_state.page == 2:
    st.markdown("## 💰 Loan Information")
    st.write("Enter loan-related details for credit risk prediction.")

    st.markdown('<div class="form-card">', unsafe_allow_html=True)

    st.session_state.loan_intent = st.selectbox(
        "Loan Intent",
        ["EDUCATION", "MEDICAL", "VENTURE", "PERSONAL", "DEBTCONSOLIDATION", "HOMEIMPROVEMENT"],
        index=["EDUCATION", "MEDICAL", "VENTURE", "PERSONAL", "DEBTCONSOLIDATION", "HOMEIMPROVEMENT"].index(st.session_state.loan_intent)
    )

    st.session_state.loan_grade = st.selectbox(
        "Loan Grade",
        ["A", "B", "C", "D", "E", "F", "G"],
        index=["A", "B", "C", "D", "E", "F", "G"].index(st.session_state.loan_grade)
    )

    st.session_state.loan_amnt = st.number_input(
        "Loan Amount",
        min_value=500,
        max_value=1000000,
        value=st.session_state.loan_amnt
    )

    st.session_state.loan_int_rate = st.number_input(
        "Loan Interest Rate",
        min_value=1.0,
        max_value=50.0,
        value=st.session_state.loan_int_rate
    )

    st.session_state.loan_percent_income = st.number_input(
        "Loan Percent Income",
        min_value=0.0,
        max_value=1.0,
        value=st.session_state.loan_percent_income
    )

    debt_to_income_ratio = st.session_state.loan_amnt / st.session_state.person_income

    st.metric(
        label="Debt-to-Income Ratio",
        value=f"{debt_to_income_ratio:.2f}"
    )

    st.markdown('</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅️ Back", use_container_width=True):
            st.session_state.page = 1
            st.rerun()

    with col2:
        if st.button("Next: Prediction ➡️", use_container_width=True):
            st.session_state.page = 3
            st.rerun()

# Page 3: Prediction
elif st.session_state.page == 3:
    st.markdown("## 🎯 Credit Risk Prediction")
    st.write("Review the applicant details and generate prediction.")

    debt_to_income_ratio = st.session_state.loan_amnt / st.session_state.person_income

    summary_data = pd.DataFrame({
        "Feature": [
            "Person Age",
            "Annual Income",
            "Home Ownership",
            "Employment Length",
            "Previous Default",
            "Credit History Length",
            "Loan Intent",
            "Loan Grade",
            "Loan Amount",
            "Loan Interest Rate",
            "Loan Percent Income",
            "Debt-to-Income Ratio"
        ],
        "Value": [
            st.session_state.person_age,
            st.session_state.person_income,
            st.session_state.person_home_ownership,
            st.session_state.person_emp_length,
            st.session_state.cb_person_default_on_file,
            st.session_state.cb_person_cred_hist_length,
            st.session_state.loan_intent,
            st.session_state.loan_grade,
            st.session_state.loan_amnt,
            st.session_state.loan_int_rate,
            st.session_state.loan_percent_income,
            round(debt_to_income_ratio, 2)
        ]
    })

    st.markdown("### 📌 Input Summary")
    st.dataframe(summary_data, use_container_width=True, hide_index=True)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅️ Back", use_container_width=True):
            st.session_state.page = 2
            st.rerun()

    with col2:
        predict_button = st.button("🔍 Predict Credit Risk", use_container_width=True)

    if predict_button:
        input_data = pd.DataFrame({
            "person_age": [st.session_state.person_age],
            "person_income": [st.session_state.person_income],
            "person_home_ownership": [st.session_state.person_home_ownership],
            "person_emp_length": [st.session_state.person_emp_length],
            "loan_intent": [st.session_state.loan_intent],
            "loan_grade": [st.session_state.loan_grade],
            "loan_amnt": [st.session_state.loan_amnt],
            "loan_int_rate": [st.session_state.loan_int_rate],
            "loan_percent_income": [st.session_state.loan_percent_income],
            "cb_person_default_on_file": [st.session_state.cb_person_default_on_file],
            "cb_person_cred_hist_length": [st.session_state.cb_person_cred_hist_length],
            "debt_to_income_ratio": [debt_to_income_ratio]
        })

        categorical_columns = [
            "person_home_ownership",
            "loan_intent",
            "loan_grade",
            "cb_person_default_on_file"
        ]

        for col in categorical_columns:
            input_data[col] = label_encoders[col].transform(input_data[col])

        input_scaled = scaler.transform(input_data)

        prediction = model.predict(input_scaled)
        prediction_probability = model.predict_proba(input_scaled)

        confidence = prediction_probability[0][prediction[0]] * 100

        if prediction[0] == 1:
            st.markdown(f"""
            <div class="result-danger">
                <h2>High Credit Risk</h2>
                <p>The applicant is likely to default.</p>
                <h3>Prediction Confidence: {confidence:.2f}%</h3>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="result-success">
                <h2>Low Credit Risk</h2>
                <p>The applicant is unlikely to default.</p>
                <h3>Prediction Confidence: {confidence:.2f}%</h3>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("### Encoded Model Input")
        st.dataframe(input_data, use_container_width=True)

# Footer
st.markdown("""
<div class="footer">
    Developed by Sajeeb Khan | CodeAlpha Machine Learning Internship
</div>
""", unsafe_allow_html=True)