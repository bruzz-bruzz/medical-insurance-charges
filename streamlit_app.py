import streamlit as st

home_page = st.Page("streamlit_app.py", title="Home", icon="🏠")
predictor_page = st.Page("predictor.py", title="Predictor", icon="🏥")
about_page = st.Page("about.py", title="About", icon="ℹ️")

pg = st.navigation([home_page, predictor_page, about_page])
pg.run()

st.title("🏠 Medical Insurance Cost Predictor")
st.markdown("""
Welcome to the Medical Insurance Cost Predictor app. This tool helps you estimate medical insurance costs based on personal health information.

### Navigation
Use the sidebar to explore the different sections of this application.
""")
