import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

INPUT = "../../outputs/boq_normalized_text.csv"
OUTPUT = "../../outputs/boq_clustered_items.csv"

df = pd.read_csv(INPUT)

# Vectorize cleaned text
vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    stop_words="english",
    max_features=500
)

X = vectorizer.fit_transform(df["clean_text"])

# Heuristic: 1 cluster per ~10 items
n_clusters = max(2, len(df) // 10)

kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
df["cluster_id"] = kmeans.fit_predict(X)

df.to_csv(OUTPUT, index=False)

print(f"Clustering completed. Clusters formed: {n_clusters}")
