import streamlit as st

home_page = st.Page("home.py", title="Home", icon="🏠")
predictor_page = st.Page("predictor.py", title="Predictor", icon="🏥")
about_page = st.Page("about.py", title="About", icon="ℹ️")

pg = st.navigation([home_page, predictor_page, about_page])
pg.run()
