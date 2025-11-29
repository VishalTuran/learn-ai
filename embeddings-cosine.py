from openai import OpenAI

client = OpenAI()
import numpy as np

def get_embedding(text):
    response = client.embeddings.create(input=text, model="text-embedding-ada-002")
    return np.array(response.data[0].embedding)

texts = {
    "text1": "farts smell like roses",
    "text2": "I am batman father"
}

embeddings = {key: get_embedding(text) for key, text in texts.items()}

def cosine_similarity(A, B):
    return np.dot(A, B) / (np.linalg.norm(A) * np.linalg.norm(B))

similarity_score = cosine_similarity(embeddings["text1"], embeddings["text2"])
print(f"Cosine Similarity Score: {similarity_score:.4f}")