import streamlit as st
import os

from pdf_reader import extract_text_from_pdf
from prompt_engineering import create_prompt
from summarizer import generate_summary


# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Research Paper Summarizer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Research Paper Summarizer")
st.write("Upload a research paper in PDF format and generate an AI-powered summary using Google Gemini.")

st.markdown("---")

# Create outputs folder if it doesn't exist
os.makedirs("outputs", exist_ok=True)

# Upload PDF
uploaded_file = st.file_uploader(
    "Choose a Research Paper (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success("PDF Uploaded Successfully!")

    with st.spinner("Extracting text from PDF..."):

        extracted_text = extract_text_from_pdf(uploaded_file)

    if extracted_text.startswith("Error"):

        st.error(extracted_text)

    else:

        st.info("Text extracted successfully!")

        st.markdown("---")

        if st.button("Generate Summary"):

            with st.spinner("Generating AI Summary..."):

                prompt = create_prompt(extracted_text)

                summary = generate_summary(prompt)

            st.success("Summary Generated Successfully!")

            st.subheader("Generated Summary")

            st.write(summary)

            # Save summary
            output_path = os.path.join(
                "outputs",
                "summary.txt"
            )

            with open(output_path, "w", encoding="utf-8") as file:
                file.write(summary)

            st.download_button(
                label="Download Summary",
                data=summary,
                file_name="Research_Paper_Summary.txt",
                mime="text/plain"
            )