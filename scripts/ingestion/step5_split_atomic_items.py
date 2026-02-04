import pandas as pd
import re
from pathlib import Path

INPUT_FILE = Path("../outputs/boq_standardized.csv")
OUTPUT_FILE = Path("../outputs/boq_atomic_items.csv")

df = pd.read_csv(INPUT_FILE)

atomic_rows = []

for _, row in df.iterrows():
    text = row["raw_text"]

    # extract quantities
    quantities = re.findall(r"\b\d+(\.\d+)?\b", text)
    units = re.findall(r"\b(no|nos|item|set|m|sqm|cum|kg|ltr)\b", text)

    # split description lines
    lines = [
        l.strip()
        for l in re.split(r"\n|ref\.|,", text)
        if len(l.strip()) > 5
    ]

    # align best possible
    for i, desc in enumerate(lines):
        qty = quantities[i] if i < len(quantities) else None
        unit = units[i] if i < len(units) else None

        if qty and unit:
            atomic_rows.append({
                "description": desc,
                "quantity": qty,
                "unit": unit,
                "source_text": text
            })

atomic_df = pd.DataFrame(atomic_rows)
atomic_df.to_csv(OUTPUT_FILE, index=False)

print(f"Saved atomic BoQ items to {OUTPUT_FILE}")
