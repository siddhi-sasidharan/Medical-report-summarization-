# summarizer.py

import easyocr
import pdfplumber
from transformers import pipeline

# Load BART summarization model
summarizer = pipeline(
    task="summarization",
    model="facebook/bart-large-cnn",
    framework="pt"
)

# Initialize EasyOCR reader for images
reader = easyocr.Reader(['en'])

def summarize_text(text):
    """Summarize plain text input."""
    if len(text.split()) < 20:
        return "Please enter a longer medical report for meaningful summarization."

    summary = summarizer(
        text,
        max_length=120,
        min_length=50,
        do_sample=False
    )
    return summary[0]['summary_text']

def summarize_pdf(file):
    """Summarize a PDF medical report."""
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    if text.strip() == "":
        return "Could not extract text from PDF."
    return summarize_text(text)

def summarize_image(file):
    """Summarize medical report from an image."""
    
    # Convert Streamlit UploadedFile to bytes
    img_bytes = file.read()
    
    # EasyOCR accepts bytes
    result = reader.readtext(img_bytes, detail=0)
    extracted_text = " ".join(result)

    if extracted_text.strip() == "":
        return "Could not extract text from the image."
    return summarize_text(extracted_text)

