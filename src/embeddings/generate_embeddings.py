
import json
import os
from sentence_transformers import SentenceTransformer

# Nom du modèle
MODEL_NAME = "intfloat/multilingual-e5-small"

# Paramètres du découpage
CHUNK_SIZE = 350
CHUNK_OVERLAP = 50

# Chemins des fichiers
input_path = "data/processed/attention_is_all_you_need_chunks.json"
output_path = "data/processed/attention_is_all_you_need_embeddings.json"


# Charger le modèle
print("Chargement du modèle...")
model = SentenceTransformer(MODEL_NAME)

# Lire les chunks existants
with open(input_path, "r", encoding="utf-8") as file:
    original_chunks = json.load(file)


# Découper un texte selon le nombre de tokens
def split_into_token_chunks(text):

    tokenizer = model.tokenizer

    # Transformer le texte en tokens
    tokens = tokenizer(
    text,
    add_special_tokens=False,
    verbose=False
)["input_ids"]

    chunks = []

    step = CHUNK_SIZE - CHUNK_OVERLAP

    for start in range(0, len(tokens), step):

        chunk_tokens = tokens[start:start + CHUNK_SIZE]

        if not chunk_tokens:
            break

        # Transformer les tokens en texte
        chunk_text = tokenizer.decode(chunk_tokens)

        chunks.append(chunk_text)

        if start + CHUNK_SIZE >= len(tokens):
            break

    return chunks


# Préparer tous les chunks
all_chunks = []

for original_chunk in original_chunks:

    text = original_chunk["text"]

    # Redécouper le texte si nécessaire
    smaller_chunks = split_into_token_chunks(text)

    for chunk in smaller_chunks:

        all_chunks.append({
            "chunk_id": len(all_chunks) + 1,
            "source_chunk_id": original_chunk["chunk_id"],
            "page": original_chunk["page"],
            "text": chunk
        })


# Préparer les textes pour E5
texts = [
    "passage: " + chunk["text"]
    for chunk in all_chunks
]
# Vérifier la longueur des textes avant génération
for i, text in enumerate(texts):

    token_count = len(
        model.tokenizer(
            text,
            add_special_tokens=True
        )["input_ids"]
    )

    if token_count > model.max_seq_length:
        print("Chunk trop long :", i + 1)
        print("Nombre de tokens :", token_count)
# Générer les embeddings
print("Génération des embeddings...")

embeddings = model.encode(
    texts,
    show_progress_bar=True,
    normalize_embeddings=True
)


# Ajouter chaque vecteur à son chunk
for i, chunk in enumerate(all_chunks):

    chunk["embedding"] = embeddings[i].tolist()


# Enregistrer les résultats
os.makedirs("data/processed", exist_ok=True)

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(all_chunks, file, ensure_ascii=False, indent=4)


# Afficher les résultats
print("\nGénération terminée !")
print("Nombre de chunks :", len(all_chunks))
print("Dimension d'un embedding :", len(embeddings[0]))
print("Fichier enregistré :", output_path)
