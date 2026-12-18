import pandas as pd
import matplotlib.pyplot as plt

# Load transaction data
df = pd.read_csv("reports/transaction_type_distribution.csv")

# Create donut chart
plt.figure(figsize=(9, 7))

plt.pie(
    df["count"],
    labels=df["transaction_type"],
    autopct="%1.1f%%",
    startangle=90,
    pctdistance=0.80,
    wedgeprops={"width": 0.4, "edgecolor": "white"}
)

plt.title("Investor Transaction Type Distribution", fontsize=15)

plt.tight_layout()

# Save chart
plt.savefig(
    "reports/transaction_type_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()