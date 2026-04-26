import pickle
import streamlit as st
import pandas as pd

# Load model
model = pickle.load(open('rdf_model.pkl', 'rb'))

st.title("💼 HR Attrition Prediction App")

st.write("Predict whether an employee will leave the company")

# Inputs
age = st.number_input('Age', 18, 60, 30)
monthly_income = st.number_input('Monthly Income', 1000, 20000, 5000)
distance = st.slider('Distance From Home', 1, 30, 5)
work_life = st.slider('Work Life Balance', 1, 4, 2)
job_satisfaction = st.slider('Job Satisfaction', 1, 4, 3)

overtime = st.selectbox('Overtime', ['Yes', 'No'])
gender = st.selectbox('Gender', ['Male', 'Female'])
department = st.selectbox('Department', 
                          ['Sales', 'Research & Development', 'Human Resources'])

# Encoding
overtime = 1 if overtime == 'Yes' else 0
gender = 1 if gender == 'Male' else 0
department = {
    'Sales': 0,
    'Research & Development': 1,
    'Human Resources': 2
}[department]

# Create input data
input_data = pd.DataFrame({
    'Age': [age],
    'MonthlyIncome': [monthly_income],
    'DistanceFromHome': [distance],
    'WorkLifeBalance': [work_life],
    'JobSatisfaction': [job_satisfaction],
    'OverTime': [overtime],
    'Gender': [gender],
    'Department': [department]
})

# Prediction
if st.button("Predict"):
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ High risk: Employee may leave")
    else:
        st.success("✅ Low risk: Employee likely to stay")