# Drug Regulatory Classification App

## Overview
This project is a Machine Learning application to predict whether a pharmaceutical drug is regulated or non-regulated based on multiple features such as dosage, price, production cost, and other relevant factors. The model uses a Random Forest Classifier and is deployed using Streamlit for interactive predictions.

---

## Features
- Predict regulatory status: Regulated / Non-Regulated  
- Interactive web application using Streamlit  
- Real-time predictions  
- Uses multiple important features including dosage, cost, and drug characteristics  

---

## Tech Stack
- Python  
- Pandas, NumPy  
- Scikit-learn  
- Joblib  
- Streamlit  

---

## Project Workflow
1. Data Preparation  
   - Data cleaning and preprocessing  
   - Feature selection  
   - One-hot encoding for categorical variables  

2. Model Training  
   - Random Forest Classifier used  
   - Model trained on selected features  
   - Model saved using Joblib  

3. Deployment  
   - Streamlit app created  
   - User inputs taken via UI  
   - Prediction displayed in real-time  

---

## How to Run
```bash
pip install streamlit scikit-learn pandas numpy joblib
py -m streamlit run app.py
