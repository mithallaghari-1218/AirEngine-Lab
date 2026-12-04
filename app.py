import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv("experimental_data.csv")

st.title("AirEngine Lab")

pressure = st.selectbox(
    "Select Pressure (bar)",
    [3, 4, 5, 6, 7]
)

load = st.selectbox(
    "Select Load (kg)",
    [0, 0.5, 1, 1.5, 2, 2.5]
)

result = data[
    (data["Pressure"] == pressure) &
    (data["Load"] == load)
]

if not result.empty:
    rpm = result["RPM"].iloc[0]
    st.metric("Engine Speed", f"{rpm} RPM")
else:
    st.warning("Experimental reading not available.")