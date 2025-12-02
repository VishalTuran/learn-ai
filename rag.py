import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

# Initialize model and data
model = SentenceTransformer('all-MiniLM-L6-v2')
documents = ["The cat sits on the mat.", "Dogs are great pets.", "Birds can fly high in the sky."]
embeddings = {}

# Ingest and embed
for i, doc in enumerate(documents):
    embedding = model.encode(doc)
    embeddings[i] = {
        'doc': doc,
        'embedding': embedding
    }

# User query
query = "What do pets do?"
query_embedding = model.encode(query)

# Retrieve top k
top_k = 2
similarities = cosine_similarity([query_embedding], [embeddings[i]['embedding'] for i in embeddings])
top_indices = np.argsort(similarities[0])[-top_k:]

# Assemble context and generate answer
context = ' '.join([embeddings[i]['doc'] for i in top_indices])
# For actual generation, here you would use your LLM, for now we'll just print the context.
print("Context provided to LLM:", context)