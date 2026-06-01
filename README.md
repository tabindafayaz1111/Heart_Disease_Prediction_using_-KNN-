# ❤️ Heart Disease Prediction using K-Nearest Neighbors (KNN)

## Project Overview

This project uses the K-Nearest Neighbors (KNN) machine learning algorithm to predict whether a patient is at risk of heart disease based on medical attributes.

The project covers the complete machine learning workflow, including:

* Data Cleaning
* Exploratory Data Analysis (EDA)
* Feature Engineering
* Feature Scaling
* Hyperparameter Tuning
* Model Training
* Model Evaluation
* Streamlit Deployment

---

## Dataset

The dataset contains patient medical information commonly used in heart disease diagnosis.

### Features

| Feature  | Description                                            |
| -------- | ------------------------------------------------------ |
| age      | Age of patient                                         |
| sex      | Gender                                                 |
| cp       | Chest pain type                                        |
| trestbps | Resting blood pressure                                 |
| chol     | Cholesterol level                                      |
| thalach  | Maximum heart rate achieved                            |
| exang    | Exercise induced angina                                |
| oldpeak  | ST depression induced by exercise                      |
| slope    | Slope of peak exercise ST segment                      |
| ca       | Number of major vessels                                |
| thal     | Thalassemia                                            |
| target   | Heart disease prediction (0 = No Disease, 1 = Disease) |

---

## Project Workflow

### 1. Data Cleaning

* Checked missing values
* Removed duplicate records
* Verified data types

### 2. Exploratory Data Analysis

* Target class distribution
* Correlation analysis
* Feature relationship analysis
* Statistical summaries

### 3. Feature Engineering

Created additional features:

#### Age Groups

* Young
* Middle
* Senior

#### Cholesterol Groups

* Normal
* Borderline
* High

These categorical groups were converted into numerical features using one-hot encoding.

### 4. Feature Selection

The following features were removed due to low predictive contribution:

* fbs
* restecg

### 5. Feature Scaling

Since KNN is a distance-based algorithm, StandardScaler was applied to standardize feature values.

### 6. Model Training

K-Nearest Neighbors (KNN) classifier was trained using multiple values of K.

### 7. Hyperparameter Tuning

Different K values were tested and compared using accuracy scores to identify the optimal number of neighbors.

### 8. Model Evaluation

Evaluation metrics used:

* Accuracy Score
* Confusion Matrix
* Classification Report
* Cross Validation

---

## Model Performance

### Test Accuracy

**85.25%**

### Cross Validation Accuracy

**82.97%**

The model demonstrates strong generalization performance and reliable predictions on unseen data.

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-Learn
* Streamlit
* Joblib

---

## Streamlit Application

The project includes a Streamlit web application that allows users to enter patient information and receive a heart disease prediction in real time.

Run the application:

```bash
streamlit run app.py
```

---

## Project Structure

```text
heart-disease-prediction-knn/
│
├── heart.csv
├── heart_disease_knn.ipynb
├── app.py
├── heart_knn_model.pkl
├── scaler.pkl
└── README.md
```

---

## Future Improvements

* Perform advanced feature engineering
* Experiment with weighted KNN
* Compare KNN with Logistic Regression, Random Forest, and XGBoost
* Deploy the application to Streamlit Cloud

---

## Author

Machine Learning project developed to practice supervised classification, feature engineering, model evaluation, and deployment using K-Nearest Neighbors (KNN).
