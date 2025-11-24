from statsmodels.tsa.api import VAR
import matplotlib.pyplot as plt
from src.config import OUTPUT_FIGURES, OUTPUT_RESULTS

def estimate_var(df_var):
    model = VAR(df_var)
    results = model.fit(ic='aic')

    # summary
    with open(OUTPUT_RESULTS + "var_summary.txt", "w") as f:
        f.write(str(results.summary()))

    return results

def generate_irfs(results, impulse, responses, horizon=24):
    irf = results.irf(horizon)

    for resp in responses:
        fig = irf.plot(impulse=impulse, response=resp, orth=True)
        plt.savefig(f"{OUTPUT_FIGURES}/irf_{impulse}_{resp}.png")
        plt.close()
