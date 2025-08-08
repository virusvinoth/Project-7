import streamlit as st
import requests

st.title("🩺 Multi Disease Prediction App")

disease = st.selectbox("Select Disease", ["Heart Disease", "Diabetes", "Liver Disease"])

if disease == "Heart Disease":
    age = st.slider("Age", 20, 80)
    sex = st.selectbox("Sex", [0, 1])
    cp = st.selectbox("Chest Pain Type", [0, 1, 2, 3])
    trestbps = st.slider("Resting BP", 90, 200)
    chol = st.slider("Cholesterol", 100, 400)
    fbs = st.selectbox("Fasting Blood Sugar > 120?", [0, 1])
    restecg = st.selectbox("Rest ECG", [0, 1, 2])
    thalach = st.slider("Max Heart Rate", 70, 200)
    exang = st.selectbox("Exercise Induced Angina", [0, 1])
    oldpeak = st.slider("Oldpeak", 0.0, 6.0)
    slope = st.selectbox("Slope", [0, 1, 2])
    ca = st.selectbox("CA", [0, 1, 2, 3, 4])
    thal = st.selectbox("Thal", [0, 1, 2])
    features = [age, sex, cp, trestbps, chol, fbs, restecg, thalach,
                exang, oldpeak, slope, ca, thal]
    endpoint = "http://localhost:8000/heart"

elif disease == "Diabetes":
    pregnancies = st.slider("Pregnancies", 0, 20)
    glucose = st.slider("Glucose", 0, 200)
    bp = st.slider("Blood Pressure", 0, 122)
    skin = st.slider("Skin Thickness", 0, 100)
    insulin = st.slider("Insulin", 0, 846)
    bmi = st.slider("BMI", 0.0, 67.1)
    dpf = st.slider("Diabetes Pedigree Function", 0.0, 2.5)
    age = st.slider("Age", 21, 81)
    features = [pregnancies, glucose, bp, skin, insulin, bmi, dpf, age]
    endpoint = "http://localhost:8000/predict/diabetes"

if st.button("Predict"):
    response = requests.post(endpoint, json=features)
    if response.status_code == 200:
        risk = response.json()["risk_score"]
        st.success(f"Risk Score: {risk:.2f}")
    else:
        st.error(f"Error: {response.text}")
