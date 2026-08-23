# AI Image Caption Generator

A simple AI image captioning app built with **Python, PyTorch, Hugging Face Transformers, BLIP, Pillow, and Streamlit**.

Upload an image and the pretrained **BLIP (`Salesforce/blip-image-captioning-base`)** model generates a natural-language caption.

## Demo

```text
Image → BLIP → Generated Caption
```

Example:

> `a white dog sitting in the grass with its tongue out`

## Features

* Upload JPG, JPEG, and PNG images
* Preview uploaded images
* Generate AI captions
* Runs locally on CPU
* Simple Streamlit interface
* No API key required

## How It Works

```text
Image
  ↓
Pillow
  ↓
BLIP Processor
  ↓
PyTorch Tensor
  ↓
Pretrained BLIP
  ↓
Generated Tokens
  ↓
Caption
```

## Tech Stack

* Python
* PyTorch
* Hugging Face Transformers
* BLIP
* Pillow
* Streamlit

## Project Structure

```text
image-caption-generator/
├── app.py
├── test_caption.py
├── requirements.txt
├── README.md
├── .gitignore
└── examples/
```

## Installation

```bash
git clone https://github.com/shrawanikapse09/image-caption-generator.git
cd image-caption-generator

python -m venv venv
.\venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

Open the local URL shown by Streamlit.

## Current Version

### v1.0 — Pretrained Model ✅

This version uses a **pretrained BLIP model for inference**. No model training or fine-tuning is performed.

### v2.0 — Fine-Tuning 🚧

Planned improvements:

* Fine-tune BLIP on a small dataset
* Add training and validation
* Evaluate generated captions
* Compare pretrained vs fine-tuned results

## What I Learned

* Image preprocessing
* PyTorch tensors
* Vision-language models
* Pretrained model inference
* Token generation and decoding
* Streamlit
* Git and GitHub
