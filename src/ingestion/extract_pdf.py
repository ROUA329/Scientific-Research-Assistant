
import pymupdf

# 1. Ouvrir le document PDF
pdf_path = "data/pdfs/attention_is_all_you_need.pdf"

document = pymupdf.open(pdf_path)

# 2. Afficher le nombre de pages
print("Nombre de pages :", document.page_count)

# 3. Parcourir les pages
for page_number, page in enumerate(document, start=1):

    # 4. Extraire le texte
    text = page.get_text("text", sort=True)

    # 5. Afficher le résultat
    print("\n========== PAGE", page_number, "==========")
    print(text)

# 6. Fermer le document
document.close()
