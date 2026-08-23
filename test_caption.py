from transformers import BlipProcessor
from transformers import BlipForConditionalGeneration
from PIL import Image

processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

print("Processor loaded successfully!")
print("Model loaded successfully!")

image = Image.open("examples/dog.jpg").convert("RGB")

print("Image loaded successfully!")

inputs = processor(images=image, return_tensors="pt")

print("Image processed successfully!")

output = model.generate(**inputs, max_new_tokens=30)

print("Caption tokens generated!")

caption = processor.decode(output[0], skip_special_tokens=True)

print("Caption:", caption)