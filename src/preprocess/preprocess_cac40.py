import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROC_DIR = Path("data/processed")

def preprocess_cac40(
        input_file="cac40.csv",
        output_file="cac40_processed.csv"):

    input_path = RAW_DIR / input_file
    output_path = PROC_DIR / output_file

    # Lecture brute
    df = pd.read_csv(input_path)

    # Formatage date
    df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d")

    # Indexation + tri
    df = df.set_index("date").sort_index()

    # Mensualisation : last observation of month
    df_m = df.resample("M").last()

    # Renommage propre
    df_m = df_m.rename(columns={"close": "cac40"})

    # Export
    df_m.to_csv(output_path)
    print(f"Série CAC40 mensualisée sauvegardée dans {output_path}")


if __name__ == "__main__":
    preprocess_cac40()
