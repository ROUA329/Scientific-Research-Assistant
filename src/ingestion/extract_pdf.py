import pymupdf
import re
import json
import os

# Chemin du PDF à traiter
pdf_path = "data/pdfs/attention_is_all_you_need.pdf"

# Fonction pour nettoyer le texte
def clean_text(text):

    # Remplacer plusieurs espaces ou tabulations par un seul espace
    text = re.sub(r"[ \t]+", " ", text)

    # Supprimer les espaces au début et à la fin des lignes
    text = re.sub(r" *\n *", "\n", text)

    # Remplacer plusieurs lignes vides par une seule
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Supprimer les espaces et lignes vides au début et à la fin
    return text.strip()


# Liste qui contiendra les pages extraites
pages = []

# Ouvrir le document PDF
document = pymupdf.open(pdf_path)

# Parcourir toutes les pages
for page_number, page in enumerate(document, start=1):

    # Extraire le texte de la page
    text = page.get_text("text", sort=True)

    # Nettoyer le texte extrait
    cleaned_text = clean_text(text)

    # Ajouter la page et son texte à notre liste
    pages.append({
        "page": page_number,
        "text": cleaned_text
    })

# Fermer le PDF
document.close()

# Créer le dossier de destination s'il n'existe pas
os.makedirs("data/processed", exist_ok=True)

# Chemin du fichier JSON de sortie
output_path = "data/processed/attention_is_all_you_need.json"

# Enregistrer les pages dans un fichier JSON
with open(output_path, "w", encoding="utf-8") as file:
    json.dump(pages, file, ensure_ascii=False, indent=4)

# Afficher les informations du traitement
print("Extraction terminée !")
print("Nombre de pages :", len(pages))
print("Fichier enregistré :", output_path)

# Afficher un aperçu du texte de la première page
if pages:
    print("\nAperçu de la première page :")
    print(pages[0]["text"][:500])