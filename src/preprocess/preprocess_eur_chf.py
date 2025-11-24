import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROC_DIR = Path("data/processed")

def preprocess_eur_chf(
        input_file="eur_chf.csv",
        output_file="eur_chf_processed.csv",
        convert_to_billions=True):

    input_path = RAW_DIR / input_file
    output_path = PROC_DIR / output_file

    # Lecture en sautant les 6 lignes de métadonnées
    df = pd.read_csv(input_path, skiprows=6, header=None, sep=";")

    # Renommage
    df.columns = ["date", "eur_chf_raw"]

    # Suppression des lignes avec valeurs manquantes
    df = df[df["eur_chf_raw"] != "-"]

    # Correction virgule -> point et transformation en float
    df["eur_chf_raw"] = (
        df["eur_chf_raw"]
        .str.replace(",", ".")
        .astype(float)
    )

    # Conversion optionnelle en milliards
    df["eur_chf"] = df["eur_chf_raw"] / 1000 if convert_to_billions else df["eur_chf_raw"]

    # Formatage date
    df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d")

    # Index + tri + colonnes finales
    df = df.set_index("date").sort_index()
    df = df[["eur_chf"]]

    # Export
    df.to_csv(output_path)
    print(f"Série crédits ménages sauvegardée dans {output_path}")


if __name__ == "__main__":
    preprocess_eur_chf()
