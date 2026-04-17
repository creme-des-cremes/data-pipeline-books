import pandas as pd

def transform_books(file_path="data/raw_books.csv"):
    df = pd.read_csv(file_path)

    # Nettoyage du prix
    df["price_gbp"] = df["price"].str.replace(r"[^0-9.]", "", regex=True).astype(float)
    
    # --- Ma contribution : Conversion en CFA ---
    # Taux approximatif : 1 GBP = 780 XOF
    df["price_xof"] = (df["price_gbp"] * 780).round(0)
    
    # Nettoyer la disponibilité
    df["availability"] = df["availability"].str.extract('(\d+)').fillna(0).astype(int)

    df["category"] = "Books"
    return df

if __name__ == "__main__":
    df_clean = transform_books()
    df_clean.to_csv("data/clean_books.csv", index=False)
    print("Transformation terminée : data/clean_books.csv")
