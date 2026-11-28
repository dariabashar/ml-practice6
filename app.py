import streamlit as st
import requests

API_URL = "http://localhost:8000/predict"

st.set_page_config(page_title="Iriska Classifier", page_icon="🪻")

# Decoration: lilac background and falling iris petals (only CSS, no logic here)
st.markdown(
    """
    <style>
    .stApp { background: linear-gradient(180deg, #f5f0ff, #e4d7fb); }
    .stApp h1 { color: #5b21b6 !important; text-align: center; }
    .stButton > button { background: #7c3aed; color: white; border: none; }
    .stButton > button:hover { background: #6d28d9; color: white; }
    .result {
        background: #ede4ff; color: #4c1d95; border-radius: 12px;
        padding: 16px 20px; font-size: 20px; margin-top: 16px;
    }
    .petal {
        position: fixed; top: -40px; z-index: 0; pointer-events: none;
        border-radius: 80% 0 80% 0;
        animation: fall linear infinite;
    }
    .petal::after {  /* the yellow stripe of an iris petal */
        content: ""; position: absolute; left: 45%; top: 30%;
        width: 3px; height: 35%; background: #fbbf24;
        border-radius: 2px; opacity: 0.8;
    }
    @keyframes fall {
        0%   { transform: translate(0, 0) rotate(0deg); }
        50%  { transform: translate(45px, 55vh) rotate(180deg); }
        100% { transform: translate(-25px, 110vh) rotate(360deg); }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# (left %, width px, height px, seconds, delay, colour)
petals = [
    (5, 18, 28, 10, 0, "#a78bfa"), (14, 14, 22, 13, 3, "#c4b5fd"),
    (24, 20, 32, 11, 6, "#8b5cf6"), (34, 16, 26, 14, 1, "#7c3aed"),
    (44, 18, 28, 12, 4, "#c4b5fd"), (54, 22, 34, 10, 7, "#a78bfa"),
    (64, 14, 22, 15, 2, "#8b5cf6"), (74, 18, 30, 11, 5, "#6d28d9"),
    (84, 16, 26, 13, 8, "#c4b5fd"), (93, 20, 32, 12, 3, "#a78bfa"),
]
html = ""
for left, w, h, sec, delay, color in petals:
    html += (
        f'<div class="petal" style="left:{left}%; width:{w}px; height:{h}px; '
        f'animation-duration:{sec}s; animation-delay:{delay}s; '
        f'background: linear-gradient(160deg, {color}, #5b21b6);"></div>'
    )
st.markdown(html, unsafe_allow_html=True)

st.title("🪻 Iriska Flower Classifier 🪻")
st.write("Enter lepestocki measurements (cm) and press Predict.")

col1, col2 = st.columns(2)

with col1:
    sepal_length = st.slider("Sepal length (cm)", 4.0, 8.0, 5.1, 0.1)
    petal_length = st.slider("Petal length (cm)", 1.0, 7.0, 1.4, 0.1)

with col2:
    sepal_width = st.slider("Sepal width (cm)", 2.0, 4.5, 3.5, 0.1)
    petal_width = st.slider("Petal width (cm)", 0.1, 2.5, 0.2, 0.1)

if st.button("Predict"):
    data = {
        "sepal_length": sepal_length,
        "sepal_width": sepal_width,
        "petal_length": petal_length,
        "petal_width": petal_width,
    }
    try:
        response = requests.post(API_URL, json=data)
        result = response.json()
        st.markdown(
            '<div class="result">Predicted cvetochek: <b>'
            + result["class_name"] + "</b> 🪻</div>",
            unsafe_allow_html=True,
        )
    except Exception:
        st.error("Could not reach the API. Is it running on port 8000?")
