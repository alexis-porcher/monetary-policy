import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROC_DIR = Path("data/processed")

def preprocess_industrial_production(
        input_file="ind_prod_clean.xlsx",
        output_file="ind_prod_processed.csv"):

    input_path = RAW_DIR / input_file
    output_path = PROC_DIR / output_file

    # -------------------------------
    # 1. Lecture Excel
    # -------------------------------
    df = pd.read_excel(input_path)

    # Normalisation noms de colonnes
    df.columns = ["month", "ind_prod_index"]

    # Traitement virgules -> points
    df["ind_prod_index"] = (
        df["ind_prod_index"]
        .astype(str)
        .str.replace(",", ".")
        .astype(float)
    )

    # Conversion de la colonne mois en datetime
    df["date"] = pd.to_datetime(df["month"], format="%b-%y", errors="coerce", dayfirst=True)

    df = df.set_index("date").sort_index()

    # Export CSV
    PROC_DIR.mkdir(parents=True, exist_ok=True)
    df[["ind_prod_index"]].to_csv(output_path)
    print(f"Série mensuelle de production industrielle sauvegardée dans {output_path}")


if __name__ == "__main__":
    preprocess_industrial_production(
        input_file="ind_prod_clean.xlsx",
        output_file="ind_prod_processed.csv"
    )
