import pandas as pd
from pathlib import Path
import numpy as np

RAW_DIR = Path("data/raw")
PROC_DIR = Path("data/processed")

def preprocess_pib_quarterly_excel(
        input_file="pib_france_clean.xlsx",
        output_file="pib_france_processed.csv",
        monthly_output_file="pib_france_monthly.csv",
        monthly_method="constant"):  # "constant" ou "interpolate"

    input_path = RAW_DIR / input_file
    output_path = PROC_DIR / output_file
    monthly_path = PROC_DIR / monthly_output_file

    # -------------------------------
    # 1. Lecture Excel
    # -------------------------------
    df = pd.read_excel(input_path)

    # Normalisation noms de colonnes
    df.columns = ["quarter", "pib_qoq"]

    # Traitement virgules -> points
    df["pib_qoq"] = (
        df["pib_qoq"]
        .astype(str)
        .str.replace(",", ".")
        .astype(float)
    )

    # -------------------------------
    # 2. Conversion format trimestre → date
    # -------------------------------
    def quarter_to_date(q):
        year, tq = q.split("-T")
        tq = int(tq)
        month = (tq - 1) * 3 + 1
        return pd.Timestamp(int(year), month, 1) + pd.offsets.MonthEnd(2)

    df["date"] = df["quarter"].apply(quarter_to_date)
    df = df.set_index("date").sort_index()

    # -------------------------------
    # 3. Reconstruction du PIB niveau
    # -------------------------------
    df["pib_level"] = np.nan
    df.iloc[0, df.columns.get_loc("pib_level")] = 100.0

    for i in range(1, len(df)):
        prev = df.iloc[i - 1]["pib_level"]
        delta = df.iloc[i]["pib_qoq"] / 100
        df.iloc[i, df.columns.get_loc("pib_level")] = prev * (1 + delta)

    # Log-niveau
    df["pib_log"] = np.log(df["pib_level"])

    # Export CSV trimestriel
    df[["pib_qoq", "pib_level", "pib_log"]].to_csv(output_path)
    print(f"Série PIB trimestrielle sauvegardée dans {output_path}")

    # -------------------------------
    # 4. Mensualisation
    # -------------------------------
    if monthly_method == "constant":
        # remplacer pad() par ffill() et M par ME
        df_m = df.resample("ME").ffill()

    elif monthly_method == "interpolate":
        df_m = df.resample("ME").interpolate()
        df_m["pib_log"] = np.log(df_m["pib_level"])

    else:
        raise ValueError("monthly_method must be 'constant' or 'interpolate'")

    df_m.to_csv(monthly_path)
    print(f"Série PIB mensualisée sauvegardée dans {monthly_path}")


if __name__ == "__main__":
    # Création du dossier processed si besoin
    PROC_DIR.mkdir(parents=True, exist_ok=True)
    
    # Appel de la fonction
    preprocess_pib_quarterly_excel(
        input_file="pib_france_clean.xlsx",
        output_file="pib_france_processed.csv",
        monthly_output_file="pib_france_monthly.csv",
        monthly_method="constant"
    )
