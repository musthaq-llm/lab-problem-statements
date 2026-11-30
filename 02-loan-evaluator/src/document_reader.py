"""Task 2.1: Read one loan application (PDF or DOCX)."""
from io import BytesIO

from docx import Document
from docx.table import Table
from pypdf import PdfReader


def read_document(file_name, file_bytes):
    """Return all the text in a PDF or DOCX file, including text in tables."""
    name = file_name.lower()
    if not name.endswith((".pdf", ".docx")):
        raise ValueError("Please choose a PDF or DOCX file.")
    try:
        text = read_pdf(file_bytes) if name.endswith(".pdf") else read_docx(file_bytes)
    except Exception as error:
        raise ValueError("This file could not be read.") from error
    if not text.strip():
        raise ValueError("No text found in this file.")
    return text


def read_pdf(file_bytes):
    reader = PdfReader(BytesIO(file_bytes))
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def read_docx(file_bytes):
    lines = []
    for block in Document(BytesIO(file_bytes)).iter_inner_content():
        if isinstance(block, Table):
            for row in block.rows:
                lines.append(" ".join(cell.text for cell in row.cells))
        else:
            lines.append(block.text)
    return "\n".join(lines)
