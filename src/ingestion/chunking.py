
import json
import os

# Paramètres du chunking
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# Chemins des fichiers
input_path = "data/processed/attention_is_all_you_need.json"
output_path = "data/processed/attention_is_all_you_need_chunks.json"


# Fonction pour découper le texte en chunks
def split_into_chunks(text, chunk_size, overlap):

    # Diviser le texte en mots
    words = text.split()

    chunks = []

    # Calculer le déplacement entre deux chunks
    step = chunk_size - overlap

    # Parcourir les mots avec un déplacement défini
    for start in range(0, len(words), step):

        # Extraire les mots du chunk actuel
        chunk_words = words[start:start + chunk_size]

        # Arrêter si aucun mot n'est disponible
        if not chunk_words:
            break

        # Transformer la liste de mots en texte
        chunk_text = " ".join(chunk_words)

        chunks.append(chunk_text)

        # Arrêter lorsque tous les mots ont été traités
        if start + chunk_size >= len(words):
            break

    return chunks


# Lire le fichier JSON contenant les pages
with open(input_path, "r", encoding="utf-8") as file:
    pages = json.load(file)


# Liste qui contiendra tous les chunks
all_chunks = []

# Parcourir chaque page
for page_data in pages:

    page_number = page_data["page"]
    text = page_data["text"]

    # Découper le texte de la page
    chunks = split_into_chunks(
        text,
        CHUNK_SIZE,
        CHUNK_OVERLAP
    )

    # Enregistrer chaque chunk avec ses informations
    for chunk in chunks:

        all_chunks.append({
            "chunk_id": len(all_chunks) + 1,
            "page": page_number,
            "text": chunk
        })


# Créer le dossier de destination s'il n'existe pas
os.makedirs("data/processed", exist_ok=True)

# Enregistrer les chunks dans un fichier JSON
with open(output_path, "w", encoding="utf-8") as file:
    json.dump(all_chunks, file, ensure_ascii=False, indent=4)


# Afficher les résultats
print("Chunking terminé !")
print("Nombre de pages :", len(pages))
print("Nombre de chunks :", len(all_chunks))
print("Fichier enregistré :", output_path)

# Afficher un aperçu du premier chunk
if all_chunks:
    print("\nAperçu du premier chunk :")
    print("Chunk ID :", all_chunks[0]["chunk_id"])
    print("Page :", all_chunks[0]["page"])
    print("Texte :", all_chunks[0]["text"][:500])
