import streamlit as st
import joblib
import pandas as pd

model=joblib.load("heart_knn_model.pkl")
scaler=joblib.load("scaler.pkl")

st.title("❤️ Heart Disease Prediction")
st.write("Enter patient details to predict heart disease risk.")

age=st.number_input("age",min_value=20,max_value=100,value=50)

sex=st.selectbox("gender",["female","male"])
sex=1 if sex=="male" else 0

cp=st.selectbox("chest pain type",[0,1,2,3])

trestbps=st.number_input("resting blood pressure:", min_value=80,max_value=350, value=120)

chol=st.number_input("cholestrol",min_value=100,max_value=600,value=200)

thalach=st.number_input("max heart rate achieved",min_value=60,max_value=250,value=150)

exang=st.selectbox("exercise induced angina",[0,1])

oldpeak=st.number_input("st depression (oldpeak)",min_value=0.0,max_value=10.0,value=1.0,step=0.1)

slope=st.selectbox("slope of peak exercise st segment",[0,1,2])

ca=st.selectbox("no of major vessels",[0,1,2,3,4])

thal=st.selectbox("thalassemia",[0,1,2,3])

if st.button("Predict"):

    # Age Group Features
    age_group_middle = 1 if 40 < age <= 60 else 0
    age_group_senior = 1 if age > 60 else 0

    # Cholesterol Group Features
    chol_group_borderline = 1 if 200 < chol <= 240 else 0
    chol_group_high = 1 if chol > 240 else 0

    input_data = pd.DataFrame(
        [[
            age,
            sex,
            cp,
            trestbps,
            chol,
            thalach,
            exang,
            oldpeak,
            slope,
            ca,
            thal,
            age_group_middle,
            age_group_senior,
            chol_group_borderline,
            chol_group_high
        ]],
        columns=[
            'age',
            'sex',
            'cp',
            'trestbps',
            'chol',
            'thalach',
            'exang',
            'oldpeak',
            'slope',
            'ca',
            'thal',
            'age_group_middle',
            'age_group_senior',
            'chol_group_borderline',
            'chol_group_high'
        ]
    )

    scaled_data = scaler.transform(input_data)

    prediction = model.predict(scaled_data)[0]
    proba = model.predict_proba(scaled_data)[0][1]

    if prediction == 1:
        st.error(f"⚠️ Heart Disease Detected (risk: {proba:.0%})")
    else:
        st.success(f"✅ No Heart Disease Detected (risk: {proba:.0%})")

st.caption("⚕️ For educational purposes only — not a substitute for professional medical advice.")