import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("reports/latest_fund_house_aum.csv")

# Select the latest reporting date
latest_date = df["date"].max()
df = df[df["date"] == latest_date].copy()

# Select top 10 fund houses by AUM
df = df.nlargest(10, "aum_lakh_crore")
df = df.sort_values("aum_lakh_crore")

# Create horizontal bar chart
plt.figure(figsize=(12, 7))

bars = plt.barh(
    df["fund_house"],
    df["aum_lakh_crore"]
)

# Add value labels
for bar in bars:
    width = bar.get_width()
    plt.text(
        width + 0.1,
        bar.get_y() + bar.get_height() / 2,
        f"{width:.2f}",
        va="center"
    )

plt.title("Top 10 Mutual Fund Houses by Assets Under Management")
plt.xlabel("AUM (₹ Lakh Crore)")
plt.ylabel("Fund House")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()

# Save chart
plt.savefig(
    "reports/fund_house_aum_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()