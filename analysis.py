import os
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = "data/sample_competitors.csv"
OUTPUT_DIR = "output"
SCORE_COLS = ["feature_score", "service_score", "customisation_score"]

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df = pd.read_csv(DATA_FILE)
    df = df.dropna().drop_duplicates()
    df["overall_score"] = df[SCORE_COLS].mean(axis=1).round(2)
    df = df.sort_values("overall_score", ascending=False)
    print("Competitors by overall score:")
    print(df.to_string(index=False))
    avg_price = df.groupby("product")["price_inr"].mean().sort_values(ascending=False)
    print("\nAverage price by product:")
    print(avg_price)
    ours = df[df["company"] == "Our Sample Brand"]
    if not ours.empty:
        best = df.iloc[0]
        print(f"\nGap vs Our Sample Brand: best overall is {best['company']} ({best['overall_score']}), ours is {ours.iloc[0]['overall_score']}.")
        for col in SCORE_COLS:
            gap = round(df[col].max() - ours.iloc[0][col], 2)
            print(f"- {col}: gap to best = {gap}")
    df.to_csv(os.path.join(OUTPUT_DIR, "competitor_summary.csv"), index=False)
    plt.figure(figsize=(10, 6))
    df.sort_values("price_inr").plot(kind="barh", x="company", y="price_inr", legend=False)
    plt.title("Price Comparison")
    plt.xlabel("Price (INR)")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "price_comparison.png"))
    plt.close()
    plt.figure(figsize=(10, 6))
    df.sort_values("overall_score").plot(kind="barh", x="company", y="overall_score", legend=False)
    plt.title("Overall Score Comparison")
    plt.xlabel("Overall score (1-5)")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "score_comparison.png"))
    plt.close()
    print("\nCharts and competitor_summary.csv saved in output/")

if __name__ == "__main__":
    main()
