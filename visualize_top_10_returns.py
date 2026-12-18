import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("reports/top_10_schemes_3yr_returns.csv")

# Sort by 3-year returns
df = df.sort_values(
    by="return_3yr_pct",
    ascending=True
)

# Create horizontal bar chart
plt.figure(figsize=(13, 8))

bars = plt.barh(
    df["scheme_name"],
    df["return_3yr_pct"]
)

# Add return percentages beside bars
for bar in bars:
    width = bar.get_width()

    plt.text(
        width + 0.2,
        bar.get_y() + bar.get_height() / 2,
        f"{width:.2f}%",
        va="center",
        fontsize=9
    )

# Formatting
plt.title(
    "Top 10 Mutual Fund Schemes by 3-Year Returns",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("3-Year Annualized Returns (%)")
plt.ylabel("Mutual Fund Schemes")

plt.grid(axis="x", linestyle="--", alpha=0.4)

plt.tight_layout()

# Save chart
plt.savefig(
    "reports/top_10_schemes_3yr_returns.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Top 10 schemes chart generated successfully!")