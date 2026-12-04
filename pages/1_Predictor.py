import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Predictor", page_icon="📈")
st.title("📈 Medical Insurance Cost Predictor")

@st.cache_resource
def load_model():
    return joblib.load("predictor.pkl")

model = load_model()

with st.form("prediction_form"):
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Age", min_value=18, max_value=100, value=30)
        sex = st.selectbox("Sex", ["male", "female"])
        bmi = st.number_input("BMI", min_value=10.0, max_value=50.0, value=25.0)
    with col2:
        children = st.number_input("Children", min_value=0, max_value=10, value=0)
        smoker = st.selectbox("Smoker", ["yes", "no"])
        region = st.selectbox("Region", ["southwest", "southeast", "northwest", "northeast"])

    submit = st.form_submit_button("Predict Cost")

if submit:
    input_data = pd.DataFrame({
        "age": [age],
        "sex": [0 if sex == "male" else 1],
        "bmi": [bmi],
        "children": [children],
        "smoker": [1 if smoker == "yes" else 0],
        "region": [{"southwest": 0, "southeast": 1, "northwest": 2, "northeast": 3}[region]]
    })

    pred = model.predict(input_data)[0]
    st.success(f"Estimated Medical Insurance Cost: ${pred:,.2f}")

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