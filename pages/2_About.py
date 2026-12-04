import streamlit as st

st.set_page_config(page_title="About", page_icon="ℹ️")
st.title("ℹ️ About the Project")
st.markdown("""
This project provides an interactive interface for predicting medical insurance charges. It leverages a Machine Learning model to analyze how various factors contribute to insurance costs.

### Technical Stack
- **Frontend**: Streamlit
- **Machine Learning**: Scikit-Learn (Random Forest Regressor)
- **Data Manipulation**: Pandas
- **Serialization**: Joblib

### How it Works
The model was trained on a historical dataset of medical insurance charges. It uses key features such as:
- **Age**: Primary factor influencing long-term risk.
- **BMI**: Body Mass Index, reflecting physical health status.
- **Smoker**: Significantly impacts insurance cost calculations.
- **Region**: Geographically distributed insurance costs.

The model uses a Random Forest architecture, which is excellent for handling non-linear relationships in tabular data.

### Author
**bruzz-bruzz**
- [GitHub Profile](https://github.com/bruzz-bruzz)
- [Project Repository](https://github.com/bruzz-bruzz/medical-insurance-charges)
""")
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 20px;">
    <p>Made by bruzz-bruzz</p>
    <div style="display: flex; justify-content: center; gap: 20px;">
        <a href="https://github.com/bruzz-bruzz" target="_blank">GitHub Profile</a>
        <a href="https://github.com/bruzz-bruzz/medical-insurance-charges" target="_blank">GitHub Repository</a>
    </div>
</div>
""", unsafe_allow_html=True)