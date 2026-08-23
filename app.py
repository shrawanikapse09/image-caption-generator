import streamlit as st
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image

@st.cache_resource
def load_model():
    processor = BlipProcessor.from_pretrained(
        "Salesforce/blip-image-captioning-base"
    )

    model = BlipForConditionalGeneration.from_pretrained(
        "Salesforce/blip-image-captioning-base"
    )

    return processor, model


processor, model = load_model()

st.title("AI Image Caption Generator")

st.write("Upload an image and let AI generate a caption.")

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")

    st.image(image, caption="Uploaded Image")

    if st.button("Generate Caption"):
        with st.spinner("Generating caption..."):
            inputs = processor(
                images=image,
                return_tensors="pt"
            )

            output = model.generate(
                **inputs,
                max_new_tokens=30
            )

            caption = processor.decode(
                output[0],
                skip_special_tokens=True
            )

        st.subheader("Generated Caption")
        st.success(caption)