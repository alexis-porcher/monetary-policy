import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROC_DIR = Path("data/processed")


def preprocess_euribor_3m(input_file="euribor_3m.csv",
                          output_file="euribor_3m_processed.csv"):
    """
    Prétraitement de la série Euribor 3M (mensuelle).
    Nettoyage + renommage standardisé.
    """

    input_path = RAW_DIR / input_file
    output_path = PROC_DIR / output_file

    # Chargement
    df = pd.read_csv(input_path)

    # Sélection des colonnes utiles
    df = df[["DATE", df.columns[-1]]]

    # Renommage
    df.columns = ["date", "euribor_3m"]

    # Transformation en datetime + index
    df["date"] = pd.to_datetime(df["date"])
    df = df.set_index("date").sort_index()

    # Export
    df.to_csv(output_path)
    print(f"Série Euribor 3M sauvegardée dans {output_path}")


if __name__ == "__main__":
    preprocess_euribor_3m()
