import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROC_DIR = Path("data/processed")

def preprocess_deposits_menages(input_file="deposits_menages.csv",
                                     output_file="deposits_menages_processed.csv",
                                     convert_to_billions=True):

    input_path = RAW_DIR / input_file
    output_path = PROC_DIR / output_file

    # Lecture en sautant les lignes de métadonnées éventuelles
    df = pd.read_csv(input_path, skiprows=6, header=None, sep=";")
    df.columns = ["date", "deposits_raw"]

    # Remplacement des "-" par NaN
    df["deposits_raw"] = df["deposits_raw"].replace("-", pd.NA)

    # Remplacement de la virgule par un point et conversion en float
    df["deposits_raw"] = pd.to_numeric(df["deposits_raw"].astype(str).str.replace(",", "."), errors='coerce')

    # Conversion optionnelle en milliards
    df["deposits"] = df["deposits_raw"] / 1000 if convert_to_billions else df["deposits_raw"]

    # Formatage de la date
    df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d")
    df = df.set_index("date").sort_index()

    # Resampling mensuel + interpolation linéaire
    df = df.resample("M").interpolate(method="linear")

    df = df[["deposits"]]
    df.to_csv(output_path)
    print(f"Série dépôts menages sauvegardée dans {output_path}")

if __name__ == "__main__":
    preprocess_deposits_menages()
