import streamlit as st

lang = st.selectbox("Select your preferred programming language:",
["Python", "JavaScript", "Java", "C++", "Ruby", "C", "Other"])

st.write(f"You have selected : {lang}. Great Choice!")

if lang == "Python": #craeting python logo
    st.image("https://www.python.org/static/community_logos/python-logo.png", width=200)    
