from rag import build_rag

db = build_rag()

query = "How to plan a wedding?"
results = db.similarity_search(query, k=2)

for r in results:
    print(r.page_content)