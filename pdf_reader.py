import PyPDF2


def extract_text_from_pdf(pdf_file):
    """
    Extract text from the uploaded PDF file.

    Parameters:
        pdf_file : Uploaded PDF file

    Returns:
        text : Extracted text from all pages
    """

    text = ""

    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)

        for page in pdf_reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    except Exception as e:
        return f"Error while reading PDF: {e}"