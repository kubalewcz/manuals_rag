import pymupdf  # PyMuPDF

def clean_text(s: str) -> str:
    s = s.replace("\u00a0", " ")
    lines = [ln.strip() for ln in s.splitlines()]
    lines = [ln for ln in lines if ln]
    return "\n".join(lines)

def extract_pages(pdf_path: str) -> list[tuple[int, str]]:
    doc = pymupdf.open(pdf_path)
    out: list[tuple[int, str]] = []
    for i in range(doc.page_count):
        page = doc.load_page(i)
        text = page.get_text("text")
        out.append((i + 1, clean_text(text)))
    return out
