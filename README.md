# 📊 Customer Churn Prediction API (End-to-End Machine Learning Project)

This project is an **end-to-end machine learning system** that predicts whether a customer will churn (leave the service) or not.

It includes data preprocessing, feature engineering, model training, serialization, and deployment using **FastAPI** and **Docker**.

---

## 🚀 Project Overview

Customer churn prediction is a common problem in subscription-based businesses.  
The goal of this project is to build a machine learning model that predicts churn based on customer demographics and service usage data.

The model is exposed as a **REST API** using FastAPI for real-time inference.

---

## 🧠 Machine Learning Pipeline

The project includes the following steps:

- Data cleaning and preprocessing
- Handling categorical variables (One-Hot Encoding)
- Feature scaling using `StandardScaler`
- Model training using Scikit-learn
- Model evaluation
- Model serialization using `pickle`
- Deployment using FastAPI

---

## 🛠️ Tech Stack

- Python 🐍
- Pandas / NumPy
- Scikit-learn 🤖
- FastAPI ⚡
- Uvicorn
- Docker 🐳

---

## 📁 Project Structure

```text id="n3k9p2"
Customr_Churn_Prediction_End_To_End/
│
├── app.py                 # FastAPI application
├── churn_model.pkl        # Trained ML model
├── scaler.pkl             # Feature scaler
├── churn_prediction.ipynb # Model training notebook
├── requirements.txt       # Python dependencies
├── Dockerfile             # Docker configuration
└── README.md              # Project documentation
