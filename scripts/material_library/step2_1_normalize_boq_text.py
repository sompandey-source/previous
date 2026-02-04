import pandas as pd
import re

df = pd.read_csv("../../outputs/boq_atomic_items.csv")


def normalize(text):
    text = str(text).lower()
    text = re.sub(r"[a-z]?\d+(\.\d+)+", " ", text)  # remove item codes
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["clean_text"] = df["description"].apply(normalize)

df = df[df["clean_text"].str.len() > 3]

df.to_csv("../../outputs/boq_normalized_text.csv", index=False)

print("BoQ text normalized.")
