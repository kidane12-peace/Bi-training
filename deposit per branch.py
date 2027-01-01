
import streamlit as st

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="🏦",
    layout="centered"
)

# Blue Main Title
st.markdown("""
<h1 style='color: #1565C0; text-align: center;'>
    🏦 Bank Customer Churn Analysis
</h1>
""", unsafe_allow_html=True)

st.write("Predict whether a customer is likely to leave the bank.")

# Customer Information
st.markdown("""
<h3 style='color: #1565C0;'>
Customer Information
</h3>
""", unsafe_allow_html=True)

# Customer Age
age = st.selectbox(
    "Customer Age",
    list(range(18, 101)),
    index=12
)

# Account Balance
balance = st.selectbox(
    "Account Balance (ETB)",
    [0, 1000, 5000, 10000, 20000, 50000,
     100000, 200000, 500000, 1000000]
)

# Years with Bank
tenure = st.selectbox(
    "Years with Bank",
    list(range(0, 51)),
    index=3
)

# Number of Products
products = st.selectbox(
    "Number of Bank Products",
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
)

# Active Customer
active = st.selectbox(
    "Is the Customer Active?",
    ["Yes", "No"]
)

# Complaints
complaints = st.selectbox(
    "Has the Customer Made Complaints?",
    ["Yes", "No"]
)

# Prediction
if st.button("Predict Customer Churn"):

    risk_score = 0

    if active == "No":
        risk_score += 2

    if complaints == "Yes":
        risk_score += 2

    if tenure < 2:
        risk_score += 1

    if products == 1:
        risk_score += 1

    if balance == 0:
        risk_score += 1

    st.markdown("""
    <h3 style='color: #1565C0;'>
    Prediction Result
    </h3>
    """, unsafe_allow_html=True)

    if risk_score >= 4:
        st.error(
            "High Risk: Customer is likely to leave the bank."
        )

    elif risk_score >= 2:
        st.warning(
            "Medium Risk: Customer may leave the bank."
        )

    else:
        st.success(
            "Low Risk: Customer is likely to remain with the bank."
        )

    st.write("Customer Risk Score:", risk_score)

    st.progress(min(risk_score / 7, 1.0))
