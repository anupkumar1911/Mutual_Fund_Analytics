import pandas as pd
import matplotlib.pyplot as plt

# Load scheme performance data
file_path = "data/processed/1788499985420-bb134abf-07_scheme_performance.csv"
df = pd.read_csv(file_path)

# Remove rows with missing risk or return values
df = df.dropna(
    subset=["return_3yr_pct", "std_dev_ann_pct", "category"]
)

# Create scatter plot
plt.figure(figsize=(12, 8))

for category, group in df.groupby("category"):
    plt.scatter(
        group["std_dev_ann_pct"],
        group["return_3yr_pct"],
        label=category,
        s=90,
        alpha=0.75
    )

plt.title("Mutual Fund Risk vs Return Analysis", fontsize=16)
plt.xlabel("Annualized Standard Deviation (%)")
plt.ylabel("3-Year Annualized Return (%)")

plt.grid(True, linestyle="--", alpha=0.4)
plt.legend(title="Fund Category", bbox_to_anchor=(1.05, 1), loc="upper left")

plt.tight_layout()

# Save visualization
plt.savefig(
    "reports/risk_vs_return_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()