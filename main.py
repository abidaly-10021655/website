from random import randint
import streamlit as st

def func():
    st.write(randint(0, 10))

button = st.button("button", on_click=func)