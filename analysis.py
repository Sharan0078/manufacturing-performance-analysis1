"""
Manufacturing Performance Analysis (2024)
Assisted by Jules (ChatGPT Codex) / GPT
Contact: 24f3004935@ds.study.iitm.ac.in
"""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_PATH = Path("data/efficiency_2024.csv")
TARGET = 90.0

def main():
    df = pd.read_csv(DATA_PATH)
    df["GapToTarget"] = TARGET - df["Efficiency"]
    average = round(df["Efficiency"].mean(), 1)

    # Visualization
    plt.figure(figsize=(8,5))
    ax = plt.gca()
    ax.bar(df["Quarter"], df["Efficiency"])
    ax.axhline(TARGET, linestyle="--", linewidth=2, label=f"Target = {int(TARGET)}")
    for x, y in zip(df["Quarter"], df["Efficiency"]):
        ax.text(x, y + 0.4, f"{y:.2f}", ha="center", va="bottom", fontsize=9)
    ax.set_title("Equipment Efficiency Rate — 2024")
    ax.set_ylabel("Efficiency")
    ax.set_ylim(0, max(TARGET, df['Efficiency'].max()) + 10)
    ax.legend()
    plt.tight_layout()
    plt.savefig("efficiency_trend.png", dpi=180)
    plt.close()

    # Console summary (useful for CI logs)
    print("=== 2024 Equipment Efficiency Summary ===")
    print(df.to_string(index=False))
    print(f"\nAverage Efficiency (must match README): {average:.1f}")
    print(f"Shortfall vs Target {TARGET:.0f}: {TARGET - average:.1f} points")
    print("\nGap by Quarter (positive = below target):")
    print(df[["Quarter", "GapToTarget"]].to_string(index=False))

if __name__ == "__main__":
    main()

# LLM assistance: Prepared with Jules (ChatGPT Codex).
