import pandas as pd
import re

INPUT = "../outputs/boq_atomic_items.csv"
OUTPUT = "../outputs/boq_clean_descriptions_v2.csv"

def has_real_words(text):
    # must contain alphabetic words longer than 3 chars
    words = re.findall(r"[a-zA-Z]{4,}", text)
    return len(words) > 0

def remove_codes(text):
    # remove patterns like d3030.70.238000 or 60.600.6150.61500.10
    text = re.sub(r"[a-z]?\d+(\.\d+)+", " ", text)
    return re.sub(r"\s+", " ", text).strip()

clean_rows = []
current_context = ""

df = pd.read_csv(INPUT)

for _, row in df.iterrows():
    raw_desc = str(row["description"]).lower().strip()

    # detect section headers
    if any(k in raw_desc for k in [
        "mechanical installation",
        "plumbing works",
        "electrical installation",
        "sanitary",
        "drainage",
        "telephone",
        "intercom"
    ]):
        current_context = raw_desc
        continue

    cleaned = remove_codes(raw_desc)

    if not has_real_words(cleaned):
        continue

    full_desc = f"{current_context} - {cleaned}" if current_context else cleaned

    clean_rows.append({
        "description": full_desc,
        "quantity": row["quantity"],
        "unit": row["unit"]
    })

out = pd.DataFrame(clean_rows)
out.to_csv(OUTPUT, index=False)

print("Strict clean descriptions generated.")
