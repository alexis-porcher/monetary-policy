import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

PROC_DIR = Path("data/processed")
PLOTS_DIR = Path("output/figures/series")
PLOTS_DIR.mkdir(exist_ok=True)

# Lister tous les fichiers CSV dans processed
for file in PROC_DIR.glob("*.csv"):
    df = pd.read_csv(file, index_col=0, parse_dates=True)
    
    # Graphique de la série
    plt.figure(figsize=(10,5))
    for col in df.columns:
        plt.plot(df.index, df[col], label=col)
    plt.title(f"Série temporelle : {file.stem}")
    plt.xlabel("Date")
    plt.ylabel("Valeur")
    plt.legend()
    plt.tight_layout()
    
    # Sauvegarde
    plt.savefig(PLOTS_DIR / f"{file.stem}.png")
    plt.close()
    print(f"Graphique généré pour {file.name}")
