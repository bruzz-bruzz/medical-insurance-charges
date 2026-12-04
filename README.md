# Medical Insurance Cost Predictor

[![Streamlit App](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

## 🌐 Live Demo
Access the live application here: [Medical Insurance Cost Predictor](https://mijoxhtdl95yagw9lwdrny.streamlit.app/)

## 📖 Overview
The **Medical Insurance Cost Predictor** is an advanced, interactive machine learning application designed to estimate individual medical insurance charges. By utilizing a high-performance **Random Forest Regressor** model trained on demographic and health-related data, the application provides data-driven cost predictions, allowing users to understand the financial implications of various health factors.

## 📊 Dataset Information
The model is trained on a comprehensive dataset containing 1,338 records of insurance billing. The data includes the following features:

| Feature | Description | Data Type |
| :--- | :--- | :--- |
| **age** | Age of the primary insurance beneficiary | Integer |
| **sex** | Gender of the insurance contractor (male/female) | Binary |
| **bmi** | Body Mass Index (weight in kg / height in meters squared) | Float |
| **children** | Number of children covered by insurance | Integer |
| **smoker** | Smoking status (yes/no) | Binary |
| **region** | Geographic area of the beneficiary in the US | Categorical |
| **charges** | Individual medical costs billed by health insurance | Target (Float) |

## 🚀 Key Features
*   **Predictive Modeling:** Uses a tuned RandomForestRegressor with 2,000 estimators for robust accuracy.
*   **Multi-Page UI:** Streamlined interface with dedicated sections for Home, Prediction, and Project Information.
*   **Explainability:** Transparent cost estimation based on personalized health profiles.
*   **Clean Architecture:** Built using Streamlit’s latest navigation patterns (st.navigation).

## 🛠️ Installation & Setup
### Prerequisites
Ensure you have **Python 3.x** installed.

### Steps
1. **Clone the repository:**
   git clone https://github.com/bruzz-bruzz/medical-insurance-charges
2. **Install required dependencies:**
   pip install -r requirements.txt
3. **Train the machine learning model:**
   This will generate the predictor.pkl file used by the application.
   python train_full.py
4. **Launch the application:**
   streamlit run streamlit_app.py

## 🧠 Model Technical Details
*   **Algorithm:** RandomForestRegressor
*   **Hyperparameters:**
    *   
_estimators: 2000
    *   max_depth: 8
    *   min_samples_split: 6
    *   min_samples_leaf: 10

### Model Performance Metrics
*   **R2 Score:** 0.8794
*   **Mean Squared Error:** 18,725,840.52
*   **Mean Absolute Error:** 2,432.54
*   **Mean Absolute Percentage Error:** 0.2823

## ✍️ Author
**bruzz-bruzz**
*   [GitHub Profile](https://github.com/bruzz-bruzz)
*   [GitHub Repository](https://github.com/bruzz-bruzz/medical-insurance-charges)
