import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROC_DIR = Path("data/processed")

def preprocess_hicp_eur(
        input_file="hicp_eur.csv",
        output_file="hicp_eur_processed.csv",
        convert_to_billions=True):

    input_path = RAW_DIR / input_file
    output_path = PROC_DIR / output_file

    # Lecture en laissant pandas détecter le séparateur
    df = pd.read_csv(input_path, skiprows=6, header=None, sep=None, engine='python')

    # Renommage
    df.columns = ["date", "hicp_eur_raw"]

    # Suppression des lignes avec valeurs manquantes
    df = df[df["hicp_eur_raw"] != "-"]

    # Correction virgule -> point et transformation en float
    df["hicp_eur_raw"] = df["hicp_eur_raw"].astype(str).str.replace(",", ".").astype(float)

    # Conversion optionnelle en milliards
    df["hicp_eur"] = df["hicp_eur_raw"] / 1000 if convert_to_billions else df["hicp_eur_raw"]

    # Formatage date
    df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d")

    # Index + tri + colonnes finales
    df = df.set_index("date").sort_index()
    df = df[["hicp_eur"]]

    # Export
    df.to_csv(output_path)
    print(f"Série HICP EUR sauvegardée dans {output_path}")


if __name__ == "__main__":
    preprocess_hicp_eur()
