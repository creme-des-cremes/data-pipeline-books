import pandas as pd

def transform_books(file_path="data/raw_books.csv"):
    df = pd.read_csv(file_path)

    # Nettoyage : garder uniquement les chiffres et le point
    df["price"] = df["price"].str.replace(r"[^0-9.]", "", regex=True).astype(float)
    
    # Nettoyer la disponibilité
    df["availability"] = df["availability"].str.replace("In stock", "").str.strip()

    # Ajouter une colonne catégorie fictive
    df["category"] = "Books"

    return df

if __name__ == "__main__":
    df_clean = transform_books()
    df_clean.to_csv("data/clean_books.csv", index=False)
    print("Transformation terminée : data/clean_books.csv")
