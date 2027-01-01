
import streamlit as st

st.title("Simple calculator operation")

st.write("Perform basic mathematical calculations")

# Enter numbers
num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

# Select operation
operation = st.selectbox(
    "Choose calculation",
    ["Addition (+)", "Subtraction (-)", "Multiplication (*)", "Division (/)", "Sum"]
)

# Calculate
if st.button("Calculate"):

    if operation == "Addition (+)":
        result = num1 + num2

    elif operation == "Subtraction (-)":
        result = num1 - num2

    elif operation == "Multiplication (*)":
        result = num1 * num2

    elif operation == "Division (/)":
        if num2 != 0:
            result = num1 / num2
        else:
            st.error("Cannot divide by zero!")
            result = None

    elif operation == "Sum":
        result = num1 + num2

    if result is not None:
        st.success(f"Result: {result}")

