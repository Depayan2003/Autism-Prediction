# Autism Prediction System

A machine learning-powered web application that predicts the likelihood of Autism Spectrum Disorder (ASD) based on AQ-10 screening responses and demographic information.

## Live Demo

🚀 **Try the application:** https://autism-prediction-sys.streamlit.app

---

## Features

* AQ-10 Autism Screening Questionnaire
* Real-time ASD prediction
* Confidence score for predictions
* User-friendly Streamlit interface
* Machine Learning-based classification
* Supports demographic and medical screening inputs

---

## Tech Stack

### Frontend

* Streamlit

### Backend / Machine Learning

* Python
* Scikit-learn
* Pandas
* NumPy

### Model

* Trained Machine Learning Classification Model
* Label Encoding for categorical features

---

## Input Parameters

### AQ-10 Screening Questions

* A1_Score
* A2_Score
* A3_Score
* A4_Score
* A5_Score
* A6_Score
* A7_Score
* A8_Score
* A9_Score
* A10_Score

### Additional Information

* Age
* Gender
* Ethnicity
* Jaundice at Birth
* Family History of Autism
* Country of Residence
* Used Screening App Before
* Screening Result Score
* Relation

---

## Project Structure

```text
Autism-Prediction-System/
│
├── app.py
├── best_model.pkl
├── encoders.pkl
├── requirements.txt
├── README.md
│
└── .github/
    └── workflows/
        └── main.yml
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/autism-prediction-system.git
cd autism-prediction-system
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Locally

```bash
streamlit run app.py
```

Application will be available at:

```text
http://localhost:8501
```

---

## Model Workflow

1. User enters AQ-10 responses and demographic details.
2. Categorical features are encoded using saved label encoders.
3. Input data is arranged in the same feature order used during training.
4. The trained model predicts:

   * ASD Likely
   * ASD Not Likely
5. Confidence score is displayed to the user.

---

## CI/CD

GitHub Actions is configured to:

* Install dependencies
* Validate Python code
* Verify model artifacts
* Run automatically on push and pull requests

Workflow location:

```text
.github/workflows/main.yml
```

---

## Future Improvements

* Explainable AI (SHAP/LIME)
* Feature importance visualization
* Model retraining pipeline
* Multiple model comparison
* User report generation

---

## Disclaimer

This application is intended for educational and screening purposes only. It is not a substitute for professional medical diagnosis or consultation.

---

## Author

**Depayan Debnath**

* GitHub: https://github.com/Depayan2003
* LinkedIn: https://linkedin.com/in/depayan-debnath
* Portfolio: https://depayan.vercel.app
