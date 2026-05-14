# Credit Scoring Model

## CodeAlpha Machine Learning Internship

This project is completed as part of the **CodeAlpha Machine Learning Internship**.

## Project Overview

The **Credit Scoring Model** is a machine learning project that predicts whether a loan applicant is likely to default or not based on financial and personal information.

The model uses applicant details such as age, income, home ownership, employment length, loan intent, loan grade, loan amount, interest rate, loan percentage income, previous default history, and credit history length.

This project is created for educational purposes only and should not be used for real financial decision-making.

## Objective

The main objective of this project is to build a machine learning model that can classify applicants into low credit risk or high credit risk categories.

## Dataset

The dataset used in this project is a Credit Risk dataset containing applicant and loan-related information.

### Features

- person_age
- person_income
- person_home_ownership
- person_emp_length
- loan_intent
- loan_grade
- loan_amnt
- loan_int_rate
- loan_percent_income
- cb_person_default_on_file
- cb_person_cred_hist_length
- debt_to_income_ratio

### Target

- loan_status

Where:

- 0 = Low Credit Risk / Non-default
- 1 = High Credit Risk / Default

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Google Colab

## Machine Learning Models Used

The following models were trained and compared:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

## Project Workflow

1. Dataset Collection
2. Data Loading in Google Colab
3. Exploratory Data Analysis
4. Missing Value Handling
5. Duplicate Row Removal
6. Categorical Feature Encoding
7. Feature Engineering
8. Train-Test Split
9. Feature Scaling
10. Model Training
11. Model Evaluation
12. Best Model Selection
13. Model Saving
14. Streamlit Web App Development
15. GitHub Deployment

## Project Structure

```text
CodeAlpha_Credit_Scoring_Model/
│
├── dataset/
│   └── credit_risk_dataset.csv
│
├── notebook/
│   └── credit_scoring_model.ipynb
│
├── screenshots/
│   ├── applicant_information.png
│   ├── loan_information.png
│   └── prediction_result.png
│
├── app.py
├── credit_scoring_model.pkl
├── credit_scaler.pkl
├── label_encoders.pkl
├── model_comparison_results.csv
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone your-repository-link
```

### 2. Navigate to the Project Folder

```bash
cd CodeAlpha_Credit_Scoring_Model
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

For Windows PowerShell:

```bash
venv\Scripts\Activate
```

If activation is blocked, run:

```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then activate again:

```bash
venv\Scripts\Activate
```

### 5. Install Requirements

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit App

```bash
python -m streamlit run app.py
```

## Screenshots

### Applicant Information Page

![Applicant Information](screenshots/applicant_information.png)

### Loan Information Page

![Loan Information](screenshots/loan_information.png)

### Prediction Result Page

![Prediction Result](screenshots/prediction_result.png)

## Important Note

This project is for educational purposes only. It is not intended for real financial decision-making or professional credit approval decisions.

## Author

**Sajeeb Khan**

