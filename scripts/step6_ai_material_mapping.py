import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

boq = pd.read_csv("../outputs/boq_clean_descriptions_v2.csv")

materials = pd.read_csv("../data/material_library.csv")

# combine material name + category for better matching
material_corpus = (
    materials["material_name"] + " " + materials["category"]
).astype(str).tolist()

boq_corpus = boq["description"].astype(str).tolist()

vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    stop_words="english"
)

material_vectors = vectorizer.fit_transform(material_corpus)
boq_vectors = vectorizer.transform(boq_corpus)

similarities = cosine_similarity(boq_vectors, material_vectors)

mapped_rows = []

for i, boq_row in boq.iterrows():
    best_idx = similarities[i].argmax()
    best_score = similarities[i][best_idx]

    mapped_rows.append({
        "boq_description": boq_row["description"],
        "quantity": boq_row["quantity"],
        "unit": boq_row["unit"],
        "mapped_material": materials.iloc[best_idx]["material_name"],
        "category": materials.iloc[best_idx]["category"],
        "discipline": materials.iloc[best_idx]["discipline"],
        "confidence": round(float(best_score), 3)
    })

mapped_df = pd.DataFrame(mapped_rows)
mapped_df.to_csv("../outputs/boq_material_mapped.csv", index=False)

print("Material mapping completed (TF-IDF based).")
