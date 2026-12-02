
import json
import numpy as np
from sentence_transformers import SentenceTransformer

# Nom du modèle
MODEL_NAME = "intfloat/multilingual-e5-small"

# Chemin du fichier contenant les embeddings
input_path = "data/processed/attention_is_all_you_need_embeddings.json"

# Charger le modèle
print("Chargement du modèle...")
model = SentenceTransformer(MODEL_NAME)

# Lire les chunks et leurs embeddings
with open(input_path, "r", encoding="utf-8") as file:
    chunks = json.load(file)


# Question de l'utilisateur
query = "What is the main idea behind the Transformer architecture?"


# Transformer la question en embedding
query_embedding = model.encode(
    "query: " + query,
    normalize_embeddings=True
)


# Calculer la similarité entre la question et chaque chunk
results = []

for chunk in chunks:

    chunk_embedding = chunk["embedding"]

    similarity = np.dot(
        query_embedding,
        chunk_embedding
    )

    results.append({
        "score": float(similarity),
        "page": chunk["page"],
        "text": chunk["text"]
    })


# Trier les résultats du plus pertinent au moins pertinent
results = sorted(
    results,
    key=lambda x: x["score"],
    reverse=True
)


# Afficher les 3 meilleurs résultats
print("\nQuestion :", query)
print("\nLes 3 passages les plus pertinents :")

for i, result in enumerate(results[:3], start=1):

    print("\nRésultat", i)
    print("Score :", round(result["score"], 4))
    print("Page :", result["page"])
    print("Texte :", result["text"][:500])
    print("-" * 60)
