import yfinance as yf
import pandas as pd
from pathlib import Path


def get_cac40(start_date="2000-01-01", end_date=None):
    """
    Télécharge les données du CAC 40 (indice ^FCHI) via yfinance.
    Renvoie un DataFrame propre avec Date et Close.
    """

    symbole = "^FCHI"  # Symbole du CAC40 sur Yahoo Finance

    data = yf.download(symbole, start=start_date, end=end_date)

    if data.empty:
        raise ValueError("Aucune donnée téléchargée pour ^FCHI.")

    data = data[["Close"]].reset_index()
    data.columns = ["date", "close"]

    return data


def save_cac40(output_path="data/raw/cac40.csv", start_date="2000-01-01"):
    """
    Télécharge puis sauvegarde le CAC 40 dans un fichier CSV.
    """

    df = get_cac40(start_date=start_date)

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(output_path, index=False)

    print(f"✓ CAC40 sauvegardé dans {output_path}")


if __name__ == "__main__":
    save_cac40()
