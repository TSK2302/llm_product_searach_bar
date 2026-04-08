from sentence_transformers import CrossEncoder

model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def rerank(query, results):
    pairs = []

    for r in results:
        pairs = [(query, r["payload"].get("product_name") or r["payload"].get("image_path")) for r in results   ]

        scores = model.predict(pairs)

        reranked = sorted(
            zip(results, scores),
            key=lambda x: x[1],
            reverse=True
        )

        return [
            {
                "score": float(score),
                "payload": item["payload"]
            }
            for item, score in reranked
        ]