import streamlit as st
from ultralytics import YOLO
import cv2
import numpy as np
from PIL import Image

# Load YOLOv8 model
model = YOLO("models/best.pt")

st.title("🚨 PPE Detection App")
st.write("Upload an image or video to detect PPE (Helmet, Gloves, Mask, etc.)")

# Image Upload Section
uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file)

    # Convert to RGB if needed (handles RGBA or grayscale)
    if image.mode != "RGB":
        image = image.convert("RGB")

    st.image(image, caption="Uploaded Image", use_column_width=True)

    # Run inference
    results = model.predict(source=np.array(image))

    # Display detections
    for r in results:
        img = r.plot()
        st.image(img, caption="Detections", use_column_width=True)

# Video Upload Section
uploaded_video = st.file_uploader("Upload Video", type=["mp4", "avi", "mov"])

if uploaded_video:
    # Save the uploaded video temporarily
    temp_video_path = "temp_video.mp4"
    with open(temp_video_path, "wb") as f:
        f.write(uploaded_video.read())

    st.video(temp_video_path)

    # Run detection on video and save results
    results = model.predict(source=temp_video_path, save=True)
    st.success("Video processed! Check runs/detect/predict/ for results.")
