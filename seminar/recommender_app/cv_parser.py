from pathlib import Path

from docx import Document
from PyPDF2 import PdfReader


def parse_cv_text(file_path: str) -> str:
    path = Path(file_path)
    suffix = path.suffix.lower()

    if suffix == ".txt":
        return path.read_text(encoding="utf-8", errors="ignore")
    if suffix == ".pdf":
        return _parse_pdf(path)
    if suffix == ".docx":
        return _parse_docx(path)
    return ""


def _parse_pdf(path: Path) -> str:
    text_parts = []
    with path.open("rb") as file:
        reader = PdfReader(file)
        for page in reader.pages:
            text_parts.append(page.extract_text() or "")
    return "\n".join(text_parts).strip()


def _parse_docx(path: Path) -> str:
    doc = Document(str(path))
    text_parts = [paragraph.text for paragraph in doc.paragraphs]
    return "\n".join(text_parts).strip()
