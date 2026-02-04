import pandas as pd
from pathlib import Path
import re

TABLE_DIR = Path("../outputs/tables")
OUTPUT_FILE = Path("../outputs/boq_line_items.csv")

VALID_UNITS = [
    "no", "nos", "item", "set", "m", "sqm", "cum", "kg", "ltr"
]

rows = []

for csv_file in TABLE_DIR.glob("lattice_table_*.csv"):
    df = pd.read_csv(csv_file)
    df = df.dropna(how="all")

    for _, row in df.iterrows():
        row_text = " ".join(str(v).lower() for v in row.values)

        # must contain a unit
        if not any(u in row_text for u in VALID_UNITS):
            continue

        # must contain a quantity number
        if not re.search(r"\b\d+(\.\d+)?\b", row_text):
            continue

        # reject obvious non-item rows
        if any(bad in row_text for bad in [
            "bill no", "not applicable", "total", "summary",
            "general requirements", "sub-total"
        ]):
            continue

        rows.append(row.values.tolist())

clean_df = pd.DataFrame(rows)
clean_df.to_csv(OUTPUT_FILE, index=False)

print(f"Saved filtered BoQ line items to {OUTPUT_FILE}")
