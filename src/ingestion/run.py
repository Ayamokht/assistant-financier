import json
from pathlib import Path

from pypdf import PdfReader

from src.ingestion.chunking import chunk_text

RAW_DIR = Path("data/raw")
OUT_FILE = Path("data/processed/chunks.jsonl")


def main():
    pdfs = sorted(RAW_DIR.glob("*.pdf"))
    if not pdfs:
        print("Aucun PDF dans data/raw/")
        return

    total = 0
    with OUT_FILE.open("w", encoding="utf-8") as out:
        for pdf in pdfs:
            reader = PdfReader(pdf)
            n = 0
            for page_number, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""
                for i, chunk in enumerate(chunk_text(text)):
                    record = {
                        "source": pdf.name,
                        "page": page_number,
                        "chunk_id": f"{pdf.stem}-p{page_number}-{i}",
                        "text": chunk,
                    }
                    out.write(json.dumps(record, ensure_ascii=False) + "\n")
                    n += 1
            print(f"{pdf.name} : {len(reader.pages)} pages, {n} chunks")
            total += n
    print(f"Total : {total} chunks")


main()
