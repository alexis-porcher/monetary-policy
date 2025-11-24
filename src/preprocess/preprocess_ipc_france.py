import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROC_DIR = Path("data/processed")

def preprocess_ipc_france(
        input_file="ipc_france.csv",
        output_file="ipc_france_processed.csv"):

    input_path = RAW_DIR / input_file
    output_path = PROC_DIR / output_file

    # Lecture brute (détection auto du séparateur)
    df = pd.read_csv(input_path, sep=None, engine="python")

    # On détecte l’index de la ligne "Période"
    periode_idx = df.index[df.iloc[:, 0] == "Période"][0]

    # On garde toutes les lignes après "Période"
    df = df.iloc[periode_idx + 1:, :3]

    # Renommage propre
    df.columns = ["periode", "ipc_raw", "code"]

    # Nettoyage des valeurs manquantes
    df = df[df["ipc_raw"].notna()]

    # Conversion en float (remplacer virgule éventuelle)
    df["ipc_raw"] = (
        df["ipc_raw"]
        .astype(str)
        .str.replace(",", ".")
        .astype(float)
    )

    # Transformation AAAA-MM en date (fin de mois)
    df["date"] = pd.to_datetime(df["periode"] + "-01") + pd.offsets.MonthEnd(0)

    # Mise au bon format
    df = df.set_index("date").sort_index()
    df = df[["ipc_raw"]].rename(columns={"ipc_raw": "ipc_france"})

    # Export
    df.to_csv(output_path)
    print(f"Série IPC France sauvegardée dans {output_path}")


if __name__ == "__main__":
    preprocess_ipc_france()
