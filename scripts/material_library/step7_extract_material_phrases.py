import pandas as pd
import re

# Load clustered BoQ data
df = pd.read_csv("../../outputs/boq_clustered_items.csv")

def extract_material_phrases(text):
    if not isinstance(text, str):
        return []

    text = text.lower()

    # Remove noise
    noise_patterns = [
        r"mechanical installation.*",
        r"electrical installation.*",
        r"plumbing works.*",
        r"supply and installation of",
        r"all in accordance.*",
        r"specification.*",
        r"drawings.*",
        r"cont'd",
        r"\(.*?\)",
    ]

    for p in noise_patterns:
        text = re.sub(p, "", text)

    # Common construction material keywords
    keywords = [
        "grille", "diffuser", "pump", "pipe", "valve", "fan",
        "switch", "socket", "cable", "light", "louver",
        "duct", "meter", "cabinet", "basin", "wc", "cistern"
    ]

    phrases = []
    for k in keywords:
        if k in text:
            phrases.append(k)

    return list(set(phrases))


# Apply extraction
df["material_phrase"] = df["source_text"].apply(extract_material_phrases)

# Explode list into rows
df = df.explode("material_phrase")

# Drop empty rows
df = df[df["material_phrase"].notna()]

# Save output
df.to_csv("../../outputs/boq_material_phrases.csv", index=False)

print("Material phrase extraction completed.")
