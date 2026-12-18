from random import randint
import streamlit as st

def func():
    st.text(randint(0, 10))
    st.balloons()

button = st.button("button", on_click=func)