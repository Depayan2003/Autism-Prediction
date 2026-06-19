import streamlit as st
import pandas as pd
import pickle

# =============================
# Load Model + Encoders
# =============================
with open("best_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("encoders.pkl", "rb") as f:
    encoders = pickle.load(f)

st.title("Autism Prediction App")

st.header("AQ-10 Screening Questions")

# =============================
# A1–A10 Binary Inputs
# =============================

scores = {}
for i in range(1, 11):
    scores[f"A{i}_Score"] = st.selectbox(
        f"A{i}_Score",
        [0, 1],
        key=f"A{i}"
    )

# =============================
# Other Inputs
# =============================

age = st.number_input("Age", min_value=1, max_value=100, value=18)

gender = st.selectbox("Gender", encoders["gender"].classes_)
ethnicity = st.selectbox("Ethnicity", encoders["ethnicity"].classes_)
jaundice = st.selectbox("Jaundice at birth?", encoders["jaundice"].classes_)
austim = st.selectbox("Family history of Autism?", encoders["austim"].classes_)
country = st.selectbox("Country of Residence", encoders["contry_of_res"].classes_)
used_app_before = st.selectbox("Used app before?", encoders["used_app_before"].classes_)
relation = st.selectbox("Relation", encoders["relation"].classes_)

result = st.number_input("Screening Result Score", value=0.0)

# =============================
# Predict Button
# =============================

if st.button("Predict"):

    # Create DataFrame in EXACT training order
    input_data = pd.DataFrame([{
        **scores,
        "age": age,
        "gender": gender,
        "ethnicity": ethnicity,
        "jaundice": jaundice,
        "austim": austim,
        "contry_of_res": country,
        "used_app_before": used_app_before,
        "result": result,
        "relation": relation
    }])

    # Apply Label Encoding
    for column in encoders:
        input_data[column] = encoders[column].transform(input_data[column])

    # Ensure correct column order
    input_data = input_data[model.feature_names_in_]

    # Prediction
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    # Display Result
    if prediction == 1:
        st.error(f"ASD Likely (Confidence: {probability:.2f})")
    else:
        st.success(f"ASD Not Likely (Confidence: {1 - probability:.2f})")
