
import streamlit as st
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# ---------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Loan Default Prediction",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Loan Default Prediction System")
st.write("Machine Learning Based Credit Risk Analysis")

st.divider()

# ---------------------------------
# 2. GENERATE SAMPLE LOAN DATA
# ---------------------------------

@st.cache_resource
def train_model():

    np.random.seed(42)

    n = 5000

    data = pd.DataFrame({
        "income": np.random.randint(10000, 100001, n),
        "loan_amount": np.random.randint(20000, 800001, n),
        "loan_term": np.random.choice([12, 24, 36, 48, 60], n),
        "credit_score": np.random.randint(300, 851, n),
        "existing_debt": np.random.randint(0, 300001, n),
        "employment_years": np.random.randint(0, 31, n)
    })

    # Create synthetic default outcomes
    risk_score = (
        (data["loan_amount"] / data["income"]) * 0.8
        + (data["existing_debt"] / data["income"]) * 0.7
        - (data["credit_score"] - 600) / 150
        - data["employment_years"] * 0.04
        + data["loan_term"] / 100
        - 1.5
    )

    probability = 1 / (1 + np.exp(-risk_score))

    data["default"] = (
        np.random.random(n) < probability
    ).astype(int)

    X = data.drop("default", axis=1)
    y = data["default"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    model = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(max_iter=1000))
    ])

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    return model, accuracy, data


model, accuracy, loan_data = train_model()

# ---------------------------------
# 3. SIDEBAR
# ---------------------------------

st.sidebar.header("Navigation")

page = st.sidebar.radio(
    "Select Page",
    ["Loan Prediction", "Model Dashboard"]
)

# ---------------------------------
# 4. LOAN PREDICTION
# ---------------------------------

if page == "Loan Prediction":

    st.subheader("Enter Applicant Information")

    col1, col2 = st.columns(2)

    with col1:

        income = st.number_input(
            "Annual Income",
            min_value=10000,
            max_value=10000000,
            value=500000,
            step=10000
        )

        loan_amount = st.number_input(
            "Loan Amount",
            min_value=1000,
            max_value=10000000,
            value=200000,
            step=10000
        )

        loan_term = st.selectbox(
            "Loan Term (Months)",
            [12, 24, 36, 48, 60]
        )

    with col2:

        credit_score = st.slider(
            "Credit Score",
            300, 850, 650
        )

        existing_debt = st.number_input(
            "Existing Debt",
            min_value=0,
            max_value=10000000,
            value=50000,
            step=5000
        )

        employment_years = st.slider(
            "Years of Employment",
            0, 40, 5
        )

    st.divider()

    if st.button("Predict Loan Default", type="primary"):

        applicant = pd.DataFrame([{
            "income": income,
            "loan_amount": loan_amount,
            "loan_term": loan_term,
            "credit_score": credit_score,
            "existing_debt": existing_debt,
            "employment_years": employment_years
        }])

        prediction = model.predict(applicant)[0]

        probabilities = model.predict_proba(applicant)[0]

        default_probability = probabilities[1] * 100

        st.subheader("Prediction Results")

        result_col1, result_col2 = st.columns(2)

        with result_col1:

            st.metric(
                "Estimated Default Probability",
                f"{default_probability:.2f}%"
            )

        with result_col2:

            if default_probability >= 35:
                st.error("Higher Estimated Risk")
            else:
                st.success("Lower Estimated Risk")

        st.progress(
            int(default_probability)
        )

        if prediction == 1:
            st.warning(
                "The model predicts a higher likelihood of loan default."
            )
        else:
            st.success(
                "The model predicts a lower likelihood of loan default."
            )

        st.caption(
            "This is an educational prediction using synthetic data. "
            "It is not a real credit assessment or loan approval decision."
        )

# ---------------------------------
# 5. MODEL DASHBOARD
# ---------------------------------

elif page == "Model Dashboard":

    st.subheader("Machine Learning Model Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Sample Loans",
        f"{len(loan_data):,}"
    )

    col2.metric(
        "Model Test Accuracy",
        f"{accuracy * 100:.2f}%"
    )

    col3.metric(
        "Default Records",
        f"{loan_data['default'].sum():,}"
    )

    st.divider()

    st.subheader("Loan Default Distribution")

    default_counts = loan_data["default"].value_counts()

    chart_data = pd.DataFrame({
        "Loan Status": ["Non-Default", "Default"],
        "Number of Loans": [
            int(default_counts.get(0, 0)),
            int(default_counts.get(1, 0))
        ]
    })

    st.bar_chart(
        chart_data.set_index("Loan Status")
    )

    st.subheader("Loan Dataset Preview")

    st.dataframe(
        loan_data.head(20),
        use_container_width=True
    )

    st.subheader("Credit Score Distribution")

    st.bar_chart(
        loan_data["credit_score"].value_counts(
            bins=10
        ).sort_index()
    )

st.divider()

st.caption(
    "Loan Default Prediction | Built with Python, "
    "Scikit-learn and Streamlit"
)
