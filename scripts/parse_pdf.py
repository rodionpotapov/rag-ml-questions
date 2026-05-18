import json
from pathlib import Path

import yaml

from app.rag.pdf_parser import parse_pdf


def main() -> None:
    with open("params.yaml", "r", encoding="utf-8") as f:
        params = yaml.safe_load(f)

    raw_dir = Path(params["paths"]["raw_dir"])
    output_path = Path(params["paths"]["parsed_pages"])

    output_path.parent.mkdir(parents=True, exist_ok=True)

    pdf_paths = sorted(raw_dir.glob("*.pdf"))

    all_pages = []

    for pdf_path in pdf_paths:
        pages = parse_pdf(pdf_path)
        all_pages.extend(pages)

    with open(output_path, "w", encoding="utf-8") as f:
        for page in all_pages:
            f.write(json.dumps(page, ensure_ascii=False) + "\n")

    print(f"parsed pdf files: {len(pdf_paths)}")
    print(f"saved pages: {len(all_pages)}")
    print(f"output: {output_path}")


if __name__ == "__main__":
    main()