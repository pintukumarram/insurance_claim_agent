# src/ingestion/pdf_reader.py

import pdfplumber


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extracts text from a PDF file using pdfplumber.
    Returns combined text from all pages.
    """
    full_text = []

    try:
        with pdfplumber.open(file_path) as pdf:
            for page_number, page in enumerate(pdf.pages, start=1):
                text = page.extract_text()
                if text:
                    full_text.append(text)
                else:
                    print(f"[WARN] No text found on page {page_number}")

    except Exception as e:
        raise RuntimeError(f"Failed to read PDF file: {e}")

    return "\n".join(full_text)
