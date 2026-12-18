import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
file_path = "data/processed/1788499985420-bb134abf-07_scheme_performance.csv"
df = pd.read_csv(file_path)

# Calculate average 3-year return by category
category_returns = (
    df.groupby("category")["return_3yr_pct"]
    .mean()
    .sort_values()
)

# Create horizontal bar chart
plt.figure(figsize=(12, 8))

bars = plt.barh(
    category_returns.index,
    category_returns.values
)

# Add percentage labels
for bar in bars:
    width = bar.get_width()
    plt.text(
        width + 0.15,
        bar.get_y() + bar.get_height() / 2,
        f"{width:.2f}%",
        va="center"
    )

plt.title("Category-wise Average 3-Year Mutual Fund Returns")
plt.xlabel("Average 3-Year Return (%)")
plt.ylabel("Mutual Fund Category")
plt.grid(axis="x", linestyle="--", alpha=0.4)

plt.tight_layout()

# Save chart
plt.savefig(
    "reports/category_wise_performance.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()