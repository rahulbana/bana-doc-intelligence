from pathlib import Path
from typing import List, Dict, Any
import pdfplumber
from docx import Document as Docx
from pptx import Presentation
import openpyxl


def load_text(path: str) -> List[Dict[str, Any]]:
    p = Path(path)
    if p.suffix.lower() in [".txt", ".md"]:
        text = p.read_text(encoding='utf-8', errors='ignore')
        return [{"page": 1, "text": text, "metadata": {"source": str(p)}}]
    raise ValueError("Unsupported text format")


def load_pdf(path: str) -> List[Dict[str, Any]]:
    out = []
    with pdfplumber.open(path) as pdf:
        for i, page in enumerate(pdf.pages, start=1):
            try:
                text = page.extract_text() or ""
            except Exception:
                text = ""
            out.append({"page": i, "text": text, "metadata": {"source": path}})
    return out


def load_docx(path: str) -> List[Dict[str, Any]]:
    doc = Docx(path)
    text = "\n".join(p.text for p in doc.paragraphs)
    return [{"page": 1, "text": text, "metadata": {"source": path}}]


def load_pptx(path: str) -> List[Dict[str, Any]]:
    prs = Presentation(path)
    out = []
    for i, slide in enumerate(prs.slides, start=1):
        texts = []
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                texts.append(shape.text)
        out.append({"page": i, "text": "\n".join(texts), "metadata": {"source": path}})
    return out


def load_xlsx(path: str) -> List[Dict[str, Any]]:
    wb = openpyxl.load_workbook(path, data_only=True)
    out = []
    for ws in wb.worksheets:
        rows = []
        for r in ws.iter_rows(values_only=True):
            rows.append("\t".join("" if c is None else str(c) for c in r))
        out.append({"page": 1, "text": "\n".join(rows), "metadata": {"source": path, "sheet": ws.title}})
    return out
