# app.py

import streamlit as st
from summarizer import summarize_text, summarize_pdf, summarize_image

# --- Page config ---
st.set_page_config(
    page_title="Medical Report Summarizer 🩺",
    page_icon="❤️",
    layout="wide"
)

# --- Add custom background ---
def set_bg(url=None):
    """Set background image in Streamlit from a URL (or local file if needed)"""
    if url:
        st.markdown(
            f"""
            <style>
            .stApp {{
                background-image: url("{url}");
                background-size: cover;
                background-attachment: fixed;
            }}
            </style>
            """,
            unsafe_allow_html=True
        )

# Use a web-based medical background image (no local file needed)
set_bg("https://images.unsplash.com/photo-1588776814546-3b9f1f12e70c?fit=crop&w=1600&q=80")

# --- App title ---
st.markdown("<h1 style='text-align: center; color: white;'>🩺 Medical Report Summarization</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: white;'>Enter a medical report as Text, PDF, or Image and get a concise summary.</p>", unsafe_allow_html=True)
st.markdown("---")

# --- Tabs ---
tab1, tab2, tab3 = st.tabs(["📝 Text", "📄 PDF", "🖼️ Image"])

# --- Text Tab ---
with tab1:
    st.markdown("### Enter Medical Report Text")
    text_input = st.text_area("", height=250, placeholder="Paste your medical report here...")
    if st.button("Summarize Text", key="text"):
        if text_input.strip() == "":
            st.warning("Please enter some text!")
        else:
            with st.spinner("Generating summary..."):
                summary = summarize_text(text_input)
            st.success("**Summary:**")
            st.write(summary)

# --- PDF Tab ---
with tab2:
    st.markdown("### Upload PDF Medical Report")
    pdf_file = st.file_uploader("Choose a PDF file", type=["pdf"])
    if st.button("Summarize PDF", key="pdf"):
        if pdf_file is None:
            st.warning("Please upload a PDF file!")
        else:
            with st.spinner("Extracting text and summarizing..."):
                summary = summarize_pdf(pdf_file)
            st.success("**Summary:**")
            st.write(summary)

# --- Image Tab ---
with tab3:
    st.markdown("### Upload Image Medical Report")
    image_file = st.file_uploader("Choose an image file (PNG, JPG, JPEG)", type=["png", "jpg", "jpeg"])
    if st.button("Summarize Image", key="image"):
        if image_file is None:
            st.warning("Please upload an image file!")
        else:
            with st.spinner("Extracting text from image and summarizing..."):
                # Convert UploadedFile to bytes before passing to EasyOCR
                summary = summarize_image(image_file)
            st.success("**Summary:**")
            st.write(summary)

st.markdown("---")
st.caption("⚠️ For educational purposes only. Not a substitute for professional medical advice.")
