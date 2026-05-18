from pathlib import Path
import fitz


def parse_pdf(pdf_path: str | Path) -> list[dict]:
    pdf_path = Path(pdf_path)

    pages = []

    with fitz.open(pdf_path) as doc:
        for i, page in enumerate(doc):
            text = page.get_text("text").strip()

            if not text:
                continue

            pages.append(
                {
                    "file_name": pdf_path.name,
                    "page_number": i + 1,
                    "text": text,
                }
            )

    return pages