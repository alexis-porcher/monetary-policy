import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROC_DIR = Path("data/processed")


def preprocess_fr10y_rate(input_file="fr10y_rate.csv",
                          output_file="fr10y_rate_processed.csv"):
    """
    Prétraitement de la série taux souverain 10 ans France (mensuelle).
    Nettoyage + renommage + indexation temporelle.
    """

    input_path = RAW_DIR / input_file
    output_path = PROC_DIR / output_file

    # Chargement
    df = pd.read_csv(input_path)

    # On ne garde que la date + dernière colonne (taux)
    df = df[["DATE", df.columns[-1]]]

    # Renommage clair
    df.columns = ["date", "fr_10y_rate"]

    # Dates en datetime et index temp
    df["date"] = pd.to_datetime(df["date"])
    df = df.set_index("date").sort_index()

    # Export
    df.to_csv(output_path)
    print(f"Série taux 10 ans France sauvegardée dans {output_path}")


if __name__ == "__main__":
    preprocess_fr10y_rate()
