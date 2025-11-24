import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROC_DIR = Path("data/processed")

def preprocess_credit_entreprises(
        input_file="credit_entreprises.csv",
        output_file="credit_entreprises_processed.csv",
        convert_to_billions=True):

    input_path = RAW_DIR / input_file
    output_path = PROC_DIR / output_file

    # Lecture en sautant les 6 lignes de métadonnées
    df = pd.read_csv(input_path, skiprows=6, header=None, sep=";")

    # Renommage
    df.columns = ["date", "credit_entreprises_raw"]

    # Suppression des lignes avec valeurs manquantes
    df = df[df["credit_entreprises_raw"] != "-"]

    # Correction virgule -> point et transformation en float
    df["credit_entreprises_raw"] = (
        df["credit_entreprises_raw"]
        .str.replace(",", ".")
        .astype(float)
    )

    # Conversion optionnelle en milliards
    df["credit_entreprises"] = df["credit_entreprises_raw"] / 1000 if convert_to_billions else df["credit_entreprises_raw"]

    # Formatage date
    df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d")

    # Index + tri + colonnes finales
    df = df.set_index("date").sort_index()
    df = df[["credit_entreprises"]]

    # Export
    df.to_csv(output_path)
    print(f"Série crédits ménages sauvegardée dans {output_path}")


if __name__ == "__main__":
    preprocess_credit_entreprises()
