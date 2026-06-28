# ❤️ Heart Disease Prediction using KNN

A machine-learning web app that predicts heart-disease risk from patient details using a **K-Nearest Neighbors (KNN)** model, built with **Streamlit**.

## Demo

Enter patient details (age, blood pressure, cholesterol, etc.) and the app predicts whether heart disease is likely.

## Project structure

| File | Description |
|------|-------------|
| `app.py` | Streamlit web app |
| `heart_knn_model.pkl` | Trained KNN model |
| `scaler.pkl` | Fitted feature scaler |
| `heart.csv` | Dataset used for training |
| `heart_disease_knn.ipynb` | Notebook with data analysis & model training |
| `requirements.txt` | Python dependencies |

## Run locally

```bash
# 1. Clone the repo
git clone https://github.com/tabindafayaz1111/Heart_Disease_Prediction_using_-KNN-.git
cd Heart_Disease_Prediction_using_-KNN-

# 2. (Optional) create a virtual environment
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the app
streamlit run app.py
```

The app opens at `http://localhost:8501`.

## Deploy (make it live)

Deploy free on **[Streamlit Community Cloud](https://share.streamlit.io)**:

1. Push this project to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **New app**, select this repository, set the main file to `app.py`, and click **Deploy**.

## Disclaimer

This app is for **educational purposes only** and is not a substitute for professional medical advice.
