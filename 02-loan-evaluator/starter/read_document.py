"""Read the text of one loan application (PDF or DOCX). This file is complete.

Example:
    python read_document.py ../input-documents/loan_application_01.pdf
"""
import sys
from pathlib import Path

from docx import Document
from docx.table import Table
from pypdf import PdfReader


def read_pdf(path):
    return "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)


def read_docx(path):
    lines = []
    for block in Document(str(path)).iter_inner_content():
        if isinstance(block, Table):
            for row in block.rows:
                lines.append(" ".join(cell.text for cell in row.cells))
        else:
            lines.append(block.text)
    return "\n".join(lines)


def read_document(path):
    path = Path(path)
    if not path.is_file():
        raise ValueError(f"File not found: {path}")
    readers = {".pdf": read_pdf, ".docx": read_docx}
    reader = readers.get(path.suffix.lower())
    if reader is None:
        raise ValueError("Please use a .pdf or .docx file.")
    text = reader(path).strip()
    if not text:
        raise ValueError("No text found. A scanned PDF has pictures instead of text.")
    return text


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit("Usage: python read_document.py PATH_TO_APPLICATION")
    try:
        print(read_document(sys.argv[1]))
    except ValueError as error:
        sys.exit(str(error))
