import streamlit as st
from PIL import Image
import numpy as np
from streamlit_option_menu import option_menu



# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}
.title {
    text-align: center;
    font-size: 38px;
    font-weight: bold;
    color: #1f4e79;
}
.subtitle {
    text-align: center;
    font-size: 18px;
    color: gray;
    margin-bottom: 30px;
}
.stButton>button {
    background-color: #1f77b4;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
}
.result-box {
    padding: 20px;
    border-radius: 15px;
    background-color: #ffffff;
    box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    text-align: center;
    font-size: 24px;
    color: green;
    font-weight: bold;
}
</style> 
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown("""
    <div class="hero">
        <h1>✋ Hand Gesture Recognition</h1>
        <p>Detect hand gestures using AI in real-time</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- PAGE CONFIG (MUST BE FIRST) ----------------
st.set_page_config(
    page_title="Hand Gesture Recognition",
    page_icon="✋",
    layout="wide"
)

# ---------------- NAVBAR ----------------
selected = option_menu(
    menu_title=None,
    options=["Home", "History", "Test Gestures", "About"],
    icons=["house", "clock-history", "activity", "info-circle"],
    orientation="horizontal",
)

# ---------------- HOME ----------------
if selected == "Home":
   

    # -------- HERO SECTION --------
    st.markdown("""
    <style>
    .hero {
        background: linear-gradient(135deg, #1f4e79, #4fa3d1);
        padding: 40px;
        border-radius: 20px;
        text-align: center;
        color: white;
        margin-bottom: 30px;
    }
    .hero h1 {
        font-size: 40px;
        margin-bottom: 10px;
    }
    .hero p {
        font-size: 18px;
        opacity: 0.9;
    }
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)


    # -------- FEATURES SECTION --------
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            <h3>📤 Upload Image</h3>
            <p>Upload hand images and detect gestures instantly.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <h3>📷 Live Camera</h3>
            <p>Use webcam for real-time gesture detection.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            <h3>⚡ Fast AI</h3>
            <p>Accurate and quick predictions using AI models.</p>
        </div>
        """, unsafe_allow_html=True)

    # -------- CALL TO ACTION --------
    st.markdown("### 🚀 Get Started")
    st.write("Go to **Test Gestures** and try your first prediction!")

    if st.button("👉 Try Now"):
        st.success("Use the navbar to go to Test Gestures")

# ---------------- UPLOAD ----------------
elif selected == "History":
    st.title("Detection history")
    st.write("previous detection history appear here")

# ---------------- TEST GESTURES (FORMER CAMERA) ----------------
elif selected == "Test Gestures":

    # ✅ Sidebar appears ONLY here
    st.sidebar.title("Settings")
    confidence = st.sidebar.slider("Detection Confidence", 0.0, 1.0, 0.7)
    mode = st.sidebar.radio("Choose Input Mode", ["Upload Image", "Use Camera"])

    st.title("✋ Test Hand Gestures")

    image = None

    if mode == "Upload Image":
        uploaded_file = st.file_uploader("Upload Hand Image", type=["jpg", "png", "jpeg"])
        if uploaded_file:
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_container_width=True)
   
    elif mode == "Use Camera":
         col1,col2,col3=st.columns([1,2,1])
         with col2:
           picture = st.camera_input("Take a picture")
           if picture:
            image = Image.open(picture)
            st.image(image, caption="Captured Image", use_container_width=True)

    # Detect Button
    if image is not None:
        if st.button("Detect Gesture"):
            st.success("Detected Gesture: 👍 Thumbs Up (Dummy Output)")

# ---------------- ABOUT ----------------
elif selected == "About":
    st.title("ℹ About")
    st.write("This project detects hand gestures using AI.")
# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Hand Gesture Recognition",
    page_icon="✋",
    layout="wide"
)





# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("Developed using Streamlit | Hand Gesture Recognition Project")