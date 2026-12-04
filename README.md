# Medical Insurance Cost Predictor

[![Streamlit App](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

## Overview
The **Medical Insurance Cost Predictor** is a machine learning application designed to estimate individual medical insurance charges based on personal health and demographic attributes. By leveraging historical data and a Random Forest Regressor model, the app provides data-driven insights into potential insurance costs.

## Key Features
- **Interactive UI:** Built with [Streamlit](https://streamlit.io/) for a seamless user experience.
- **Predictive Modeling:** Uses a trained Random Forest model to estimate costs.
- **Explainable Insights:** Allows users to understand how factors like BMI, smoking status, and age contribute to insurance premiums.
- **Multi-page Navigation:** Organized into Home, Predictor, and About pages for better usability.

## Tech Stack
- **Frontend:** Streamlit
- **Backend:** Python
- **ML Framework:** Scikit-learn
- **Data Manipulation:** Pandas
- **Model Persistence:** Joblib

## Installation & Setup
1. **Clone the repository:**
   `bash
   git clone https://github.com/bruzz-bruzz/medical-insurance-charges
   cd medical-insurance-charges
   `
2. **Install dependencies:**
   `bash
   pip install -r requirements.txt
   `
3. **Train the model:**
   `bash
   python train_full.py
   `
4. **Run the app:**
   `bash
   streamlit run streamlit_app.py
   `

## Model Details
- **Algorithm:** RandomForestRegressor
- **Features utilized:** age, sex, bmi, children, smoker, 
egion
- **Performance:** Achieved high R2 scores for prediction accuracy.

## Author
**bruzz-bruzz**
- [GitHub Profile](https://github.com/bruzz-bruzz)
- [Project Repository](https://github.com/bruzz-bruzz/medical-insurance-charges)
