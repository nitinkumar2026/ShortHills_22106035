
# ==========================
# tools/pdf_tool.py (CUSTOM TOOL 1)
# ==========================
from pypdf import PdfReader


def extract_pdf_text(filepath: str) -> str:
    """
    Extracts text from a research paper PDF.
    """
    reader = PdfReader(filepath)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

