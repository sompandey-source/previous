import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load data
boq = pd.read_csv("../../outputs/boq_material_phrases.csv")
materials = pd.read_csv("../../outputs/ALL_BoQ_Material_Items.csv")

boq["text"] = boq["material_phrase"].astype(str)
materials["text"] = materials["Clean_Material_Name"].astype(str)

# TF-IDF
vectorizer = TfidfVectorizer()
tfidf = vectorizer.fit_transform(
    pd.concat([boq["text"], materials["text"]])
)

boq_vecs = tfidf[:len(boq)]
mat_vecs = tfidf[len(boq):]

# Similarity
sim = cosine_similarity(boq_vecs, mat_vecs)

best_match_idx = sim.argmax(axis=1)
confidence = sim.max(axis=1)

boq["Mapped_Material"] = materials.iloc[best_match_idx]["Clean_Material_Name"].values
boq["Category"] = materials.iloc[best_match_idx]["Category"].values
boq["Discipline"] = materials.iloc[best_match_idx]["Discipline"].values
boq["Confidence"] = confidence.round(3)

# Save
boq.to_csv("../../outputs/boq_to_material_mapping.csv", index=False)

print("BoQ → Material mapping completed.")
