from app.embeddings import model
import numpy as np
from app.config import TOP_K, MIN_SIMILARITY_SCORE


def retrieve(query, index, data, topic=None, top_k=TOP_K):
    query_vec = model.encode([query], convert_to_numpy=True)
    D, I = index.search(np.array(query_vec, dtype=np.float32), k=top_k)

    normalized_query_vec = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True,
    )[0]

    results = []
    for rank, idx in enumerate(I[0]):
        if idx < 0 or idx >= len(data):
            continue

        item = data[idx]
        if topic and item["topic"] != topic:
            continue

        question_vec = model.encode(
            [item["question"]],
            convert_to_numpy=True,
            normalize_embeddings=True,
        )[0]
        similarity = float(np.dot(normalized_query_vec, question_vec))

        candidate = dict(item)
        candidate["_distance"] = float(D[0][rank])
        candidate["_similarity"] = similarity
        results.append(candidate)

    return results


def has_relevant_context(results, min_similarity=MIN_SIMILARITY_SCORE):
    if not results:
        return False

    best_similarity = max(item.get("_similarity", -1.0) for item in results)
    return best_similarity >= min_similarity


def build_context(results):
    context_lines = []
    for item in results:
        context_lines.append(f"প্রশ্ন: {item['question']}")
        context_lines.append(f"উত্তর: {item['answer']}")
    return "\n".join(context_lines)