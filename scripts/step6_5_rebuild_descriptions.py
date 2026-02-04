import pandas as pd
import re

INPUT = "../outputs/boq_atomic_items.csv"
OUTPUT = "../outputs/boq_clean_descriptions.csv"

df = pd.read_csv(INPUT)

current_context = ""
clean_rows = []

def is_code_only(text):
    return bool(re.fullmatch(r"[a-z]?\s*d?\d+(\.\d+)+", text.lower().strip()))

for _, row in df.iterrows():
    desc = str(row["description"]).strip().lower()

    # detect section headers
    if any(word in desc for word in [
        "mechanical installation",
        "plumbing works",
        "electrical installation",
        "sanitary",
        "drainage",
        "telephone",
        "intercom"
    ]):
        current_context = desc
        continue

    # skip pure codes
    if is_code_only(desc):
        continue

    if len(desc) < 5:
        continue

    full_desc = f"{current_context} - {desc}" if current_context else desc

    clean_rows.append({
        "description": full_desc,
        "quantity": row["quantity"],
        "unit": row["unit"]
    })

clean_df = pd.DataFrame(clean_rows)
clean_df.to_csv(OUTPUT, index=False)

print("Clean descriptions generated.")
