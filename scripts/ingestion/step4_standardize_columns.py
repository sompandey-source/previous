import pandas as pd
import re
from pathlib import Path

INPUT_FILE = Path("../outputs/boq_line_items.csv")
OUTPUT_FILE = Path("../outputs/boq_standardized.csv")

df = pd.read_csv(INPUT_FILE)

STANDARD_UNITS = [
    "no", "nos", "item", "set", "m", "sqm", "cum", "kg", "ltr"
]

standard_rows = []

for _, row in df.iterrows():
    raw_values = [str(v) for v in row.values if str(v) != "nan"]
    raw_text = " ".join(raw_values).lower()

    # extract quantity
    qty_match = re.search(r"\b\d+(\.\d+)?\b", raw_text)
    quantity = qty_match.group() if qty_match else None

    # extract unit
    unit = None
    for u in STANDARD_UNITS:
        if re.search(rf"\b{u}\b", raw_text):
            unit = u
            break

    # description = text without qty & unit
    description = raw_text
    if quantity:
        description = description.replace(quantity, "")
    if unit:
        description = description.replace(unit, "")

    description = re.sub(r"\s+", " ", description).strip()

    standard_rows.append({
        "description": description,
        "unit": unit,
        "quantity": quantity,
        "raw_text": raw_text
    })

standard_df = pd.DataFrame(standard_rows)
standard_df.to_csv(OUTPUT_FILE, index=False)

print(f"Saved standardized BoQ data to {OUTPUT_FILE}")
