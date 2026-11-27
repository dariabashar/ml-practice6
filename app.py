import streamlit as st
import requests

API_URL = "http://localhost:8000/predict"

st.title("Iriska Flower Classifier")
st.write("Enter  lepestocki measurements (cm) and press Predict.")

sepal_length = st.number_input("Sepal length", min_value=0.1, value=5.1, step=0.1)
sepal_width = st.number_input("Sepal width", min_value=0.1, value=3.5, step=0.1)
petal_length = st.number_input("Petal length", min_value=0.1, value=1.4, step=0.1)
petal_width = st.number_input("Petal width", min_value=0.1, value=0.2, step=0.1)

if st.button("Predict"):
    data = {
        "sepal_length": sepal_length,
        "sepal_width": sepal_width,
        "petal_length": petal_length,
        "petal_width": petal_width,
    }
    response = requests.post(API_URL, json=data)
    result = response.json()
    st.success("Predicted cvetochek: " + result["class_name"])