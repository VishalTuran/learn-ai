from sentence_transformers import SentenceTransformer
import numpy as np

def cosine_similarity(vec_a, vec_b):
    return np.dot(vec_a, vec_b) / (np.linalg.norm(vec_a) * np.linalg.norm(vec_b))


def find_top_matches(query, embeddings, top_n=2):
    query_embedding = model.encode([query])[0]
    cosine_scores = [cosine_similarity(query_embedding, emb) for emb in embeddings]
    top_indices = np.argsort(cosine_scores)[-top_n:][::-1]
    return top_indices

model = SentenceTransformer('all-MiniLM-L6-v2')

sentences = [
    "I love programming in Python.",
    "Python is great for data analysis.",
    "I enjoy hiking and outdoor activities.",
    "Machine learning is fascinating."
]

embeddings = model.encode(sentences)

user_query = "I like programming"
top_matches = find_top_matches(user_query, embeddings)

for idx in top_matches:
    print(sentences[idx])

