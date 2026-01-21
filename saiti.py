import streamlit
streamlit.title ('სუპერ საიტი')
age=streamlit.number_input('შეიყვანე ასაკი')
if age>20:
    streamlit.title ('ბებერო')
    