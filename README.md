# 🏠 House Price Prediction - Capstone Project

## 📌 Project Overview

This project predicts house prices using Machine Learning. The model analyzes different property features such as area, bedrooms, bathrooms, age, location, and property type to estimate the house price.

This project was developed as the Week 12 Capstone Project for The Developers Arena Data Analytics & Machine Learning Internship.

---

## 🎯 Objective

- Predict house prices accurately.
- Perform complete data analysis.
- Build a Machine Learning model.
- Deploy the trained model.
- Present business insights.

---

## 📂 Project Structure

```
Week12_Capstone_Project/

│
├── data/
│   └── house_prices.csv
│
├── src/
│   ├── preprocessing.py
│   ├── model.py
│   └── utils.py
│
├── deployment/
│   ├── app.py
│   └── house_price_model.pkl
│
├── reports/
│
├── presentation/
│
├── capstone_project.ipynb
├── requirements.txt
└── README.md
```

---

## 📊 Dataset

- Total Records: 300
- Features:
  - Area
  - Bedrooms
  - Bathrooms
  - Age
  - Location
  - Property Type

Target:

- Price

---

## 🔍 Exploratory Data Analysis

Performed:

- Dataset Information
- Missing Value Check
- Statistical Summary
- Unique Value Analysis
- Price Distribution
- Scatter Plots
- Correlation Heatmap

---

## ⚙ Data Preprocessing

- Missing Value Verification
- Label Encoding
- Feature Selection
- Train-Test Split
- Feature Scaling

---

## 🤖 Machine Learning Model

Algorithm Used:

- Linear Regression

Evaluation Metrics:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

---

## 🚀 Deployment

A basic deployment application was created using Python.

The trained model is saved as:

```
deployment/house_price_model.pkl
```

Prediction can be performed using:

```
deployment/app.py
```

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- Joblib
- Jupyter Notebook

---

## 📈 Results

The Linear Regression model successfully predicts house prices based on property features.

The project demonstrates a complete end-to-end Machine Learning workflow.

---

## 👨‍💻 Author

**Danish Khan**

Data Analytics & Machine Learning Intern

The Developers Arena