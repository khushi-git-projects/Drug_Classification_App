import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("drug_model.pkl")

st.title("Drug Regulatory Classification App")

st.write("Enter details to predict whether drug is regulated or not")

# Example input (simple start)
reg_risk = st.number_input("Regulatory Risk Score")
side_effect = st.number_input("Side Effect Severity Score")
abuse_pot = st.number_input("Abuse Potential Score")
if st.button("Predict"):
    input_data = np.array([[reg_risk, side_effect, abuse_pot]])
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Regulated Drug")
    else:
        st.success("Non-Regulated Drug")


