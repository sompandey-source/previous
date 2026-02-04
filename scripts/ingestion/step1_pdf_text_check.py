import pdfplumber
from pathlib import Path

PDF_PATH = Path("../data/sample_boq.pdf")

all_text = ""

with pdfplumber.open(PDF_PATH) as pdf:
    print(f"Total pages: {len(pdf.pages)}")

    for i, page in enumerate(pdf.pages):
        print(f"\n--- Page {i+1} ---")
        text = page.extract_text()

        if text:
            print(text[:500])  # preview first 500 chars
            all_text += text
        else:
            print("NO TEXT FOUND (possibly scanned PDF)")

output_file = Path("../outputs/raw_text.txt")
output_file.write_text(all_text, encoding="utf-8")

print("\nSaved extracted text to outputs/raw_text.txt")
