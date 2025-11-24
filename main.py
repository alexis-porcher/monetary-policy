from src.load_data import load_bce_data
from src.preprocess import prepare_for_var
from src.var_model import estimate_var, generate_irfs

def main():
    df = load_bce_data()
    df_var = prepare_for_var(df)
    results = estimate_var(df_var)

    responses = [
        "inflation",
        "credit",
        "exchange_rate",
        "output_gap"
    ]
    generate_irfs(results, impulse="policy_rate", responses=responses)

if __name__ == "__main__":
    main()
