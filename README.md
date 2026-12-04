# Medical Insurance Cost Predictor

[![Streamlit App](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

## ?? Overview
The **Medical Insurance Cost Predictor** is an interactive machine learning application designed to estimate individual medical insurance charges based on personal health attributes and demographic data. By utilizing a high-performance **Random Forest Regressor** model, the application provides accurate, data-driven cost predictions, enabling users to understand the financial impact of various health-related factors.

## ?? Dataset Information
The model is trained on a comprehensive medical insurance dataset containing 1,338 entries. The data includes the following features:

| Feature | Description | Data Type |
| :--- | :--- | :--- |
| **age** | Age of the primary beneficiary | Integer |
| **sex** | Gender of the insurance contractor (male/female) | Binary (Mapped) |
| **bmi** | Body Mass Index (weight in kg / height in meters squared) | Float |
| **children** | Number of children covered by insurance | Integer |
| **smoker** | Smoking status (yes/no) | Binary (Mapped) |
| **region** | Geographic area of the beneficiary in the US | Categorical (Mapped) |
| **charges** | Individual medical costs billed by health insurance | Float (Target) |

## ?? Key Features
*   **Predictive Modeling:** Uses a tuned RandomForestRegressor (n_estimators=2000, max_depth=8) to achieve high R2 scores.
*   **Explainability:** Provides clear estimates based on user-provided inputs.
*   **Intuitive UI:** A clean, multi-page layout built with **Streamlit** for effortless navigation.
*   **Modern Architecture:** Uses st.navigation to manage separate application pages (Home, Predictor, About) without relying on directory-based routing.

## ??? Installation & Usage
### Prerequisites
Ensure you have **Python 3.x** installed on your system.

### Steps
1. **Clone the repository:**
   `ash
   git clone https://github.com/bruzz-bruzz/medical-insurance-charges
   cd medical-insurance-charges
   `
2. **Install required dependencies:**
   `ash
   pip install -r requirements.txt
   `
3. **Train the model:**
   This script processes the data.csv, trains the regressor, and saves it as predictor.pkl.
   `ash
   python train_full.py
   `
4. **Launch the application:**
   `ash
   streamlit run streamlit_app.py
   `

## ?? Model Technical Details
*   **Algorithm:** Random Forest Regressor
*   **Hyperparameters:**
    *   
_estimators: 2000
    *   max_depth: 8
    *   min_samples_split: 6
    *   min_samples_leaf: 10
*   **Evaluation:** The model is optimized using mean_squared_error and 2_score to ensure high prediction reliability.

## ?? Author
**bruzz-bruzz**
*   [GitHub Profile](https://github.com/bruzz-bruzz)
*   [GitHub Repository](https://github.com/bruzz-bruzz/medical-insurance-charges)
