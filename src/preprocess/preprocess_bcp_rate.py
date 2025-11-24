import pandas as pd
from pathlib import Path


def preprocess_bce_rate(input_path="data/raw/bce_rate.csv",
                        output_path="data/processed/bce_rate_clean.csv"):
    """
    Prétraitement du taux MRO de la BCE
    - Lecture du CSV
    - Conversion de la colonne DATE en datetime
    - Nettoyage des colonnes inutiles
    - Renommage cohérent
    - Suppression des doublons éventuels
    """

    df = pd.read_csv(input_path)

    # 1. Conversion de la colonne de date principale
    df["DATE"] = pd.to_datetime(df["DATE"], format="%Y-%m-%d")

    # 2. Renommage des colonnes pour standardiser
    value_col = df.columns[-1]  # La dernière colonne = valeur du taux
    df = df.rename(columns={
        "DATE": "date",
        value_col: "bce_rate"
    })

    # 3. Suppression des colonnes inutiles
    if "TIME PERIOD" in df.columns:
        df = df.drop(columns=["TIME PERIOD"])

    # 4. Tri chronologique
    df = df.sort_values("date")

    # 5. Gestion des doublons éventuels
    df = df.drop_duplicates(subset="date")

    # 6. Export propre
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)

    print(f"✓ bce_rate prétraité et sauvegardé dans {output_path}")

    return df


if __name__ == "__main__":
    preprocess_bce_rate()
