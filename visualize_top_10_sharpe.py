import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("reports/top_10_schemes_sharpe_ratio.csv")

# Select top 10 schemes by Sharpe Ratio
df = df.nlargest(10, "sharpe_ratio")
df = df.sort_values("sharpe_ratio")

# Create horizontal bar chart
plt.figure(figsize=(12, 7))

bars = plt.barh(
    df["scheme_name"],
    df["sharpe_ratio"]
)

# Add value labels
for bar in bars:
    width = bar.get_width()
    plt.text(
        width + 0.05,
        bar.get_y() + bar.get_height() / 2,
        f"{width:.2f}",
        va="center"
    )

plt.title("Top 10 Mutual Fund Schemes by Sharpe Ratio")
plt.xlabel("Sharpe Ratio")
plt.ylabel("Mutual Fund Scheme")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()

# Save chart
plt.savefig(
    "reports/top_10_schemes_sharpe_ratio.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()