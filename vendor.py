import pandas as pd
from sentence_transformers import SentenceTransformer, util

# Load model
model = SentenceTransformer(
    "all-MiniLM-L6-v2",
    cache_folder="models",          # keep models in project
    trust_remote_code=True
)

# Load dataset
df = pd.read_csv("data/vendors.csv")
df.columns = df.columns.str.strip().str.lower()

# 🔥 Create text representation
df["text"] = df.apply(
    lambda x: f"{x['category']} {x['tags']} {x['city']}",
    axis=1
)

# 🔥 Precompute embeddings
vendor_embeddings = model.encode(df["text"].tolist(), convert_to_tensor=True)


def get_vendors_semantic(query, city, category):

    # 🔹 Better query (more context)
    query = f"{query} {category} services in {city}"

    query_embedding = model.encode(query, convert_to_tensor=True)

    # 🔹 Compute similarity
    scores = util.cos_sim(query_embedding, vendor_embeddings)[0]
    df["score"] = scores.cpu().numpy()

    # 🔥 FILTER PROPERLY
    results = df[
        (df["city"].str.lower() == city.lower()) &
        (df["category"].str.lower() == category.lower())
    ]

    # 🔹 Sort by similarity
    results = results.sort_values(by="score", ascending=False)

    return results.head(3).to_dict(orient="records")
