import streamlit as st
import os
from model import detect_objects, llm_analysis

st.set_page_config(page_title="Smart Border Surveillance")

st.title("🛡️ AI Smart Border Surveillance System")

# Choose dataset
option = st.selectbox("Select Dataset", ["Human", "Weapon"])

# Path selection
if option == "Human":
    path = "dataset/human detection dataset/0"

else:
    path = "dataset/weapon_detection/train/images"

# Load images
images = os.listdir(path)

selected_img = st.selectbox("Choose Image", images)

img_path = os.path.join(path, selected_img)

# Show image
st.image(img_path, caption="Selected Image", use_column_width=True)

# Detect
if st.button("Analyze Threat"):

    detected = detect_objects(img_path)

    st.subheader("🔍 Objects Detected")
    st.write(detected)

    report = llm_analysis(detected, img_path)

    st.subheader("🧠 AI Threat Report")
    st.write(report)