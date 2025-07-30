import streamlit as st
from PIL import Image
from potato_disease_classifier import predict_disease

st.title("Potato Disease Classification")
st.write("Upload an image of a potato leaf to classify the disease.")

# File uploader for users to upload an image
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Display the uploaded image
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Image', use_column_width=True)
    st.write("Classifying...")
    
    # Make predictions
    predicted_class, confidence = predict_disease(uploaded_file)
    st.write(f"**Prediction**: {predicted_class}")
    st.write(f"**Confidence**: {confidence:.2f}")
