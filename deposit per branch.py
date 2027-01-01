
import streamlit as st

st.set_page_config(page_title="Customer Churn predection", page_icon="🏦")

st.title("🏦 Bank Customer Classification")
st.write("Predict whether a customer is likely to leave the bank.")

st.header("Customer Information")

age = st.number_input("Customer Age", min_value=18, max_value=100, value=30)

balance = st.number_input(
    "Account Balance (ETB)",
    min_value=0.0,
    value=10000.0
)

tenure = st.number_input(
    "Years with Bank",
    min_value=0,
    max_value=50,
    value=3
)

products = st.number_input(
    "Number of Bank Products",
    min_value=1,
    max_value=10,
    value=2
)

active = st.selectbox(
    "Is the Customer Active?",
    ["Yes", "No"]
)

complaints = st.selectbox(
    "Has the Customer Made Complaints?",
    ["Yes", "No"]
)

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

    st.subheader("Prediction Result")

    if risk_score >= 4:
        st.error("High Risk: Customer is likely to leave the bank.")

    elif risk_score >= 2:
        st.warning("Medium Risk: Customer may leave the bank.")

    else:
        st.success("Low Risk: Customer is likely to remain with the bank.")

    st.write("Customer Risk Score:", risk_score)
