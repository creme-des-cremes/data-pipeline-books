from extract import extract_books
from transform import transform_books
from load import load_books
import os
import pandas as pd

# Créer le dossier data s'il n'existe pas
if not os.path.exists("data"):
    os.makedirs("data")

# Étapes ETL
print("Début du pipeline ETL...")
# Extract
df_raw = extract_books()
df_raw.to_csv("data/raw_books.csv", index=False)
print("Extraction terminée.")

# Transform
df_clean = transform_books("data/raw_books.csv")
df_clean.to_csv("data/clean_books.csv", index=False)
print("Transformation terminée.")

# Load
load_books("data/clean_books.csv")
print("Pipeline terminé avec succès !")
