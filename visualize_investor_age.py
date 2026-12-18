import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("reports/investor_age_distribution.csv")

# Define the correct age-group order
age_order = ["18-25", "26-35", "36-45", "46-55", "56+"]

# Sort age groups
df["age_group"] = pd.Categorical(
    df["age_group"],
    categories=age_order,
    ordered=True
)

df = df.sort_values("age_group")

# Create bar chart
plt.figure(figsize=(10, 6))

bars = plt.bar(
    df["age_group"].astype(str),
    df["count"]
)

# Display values above bars
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{int(height):,}",
        ha="center",
        va="bottom"
    )

# Formatting
plt.title("Investor Age Distribution", fontsize=16, fontweight="bold")
plt.xlabel("Investor Age Group", fontsize=12)
plt.ylabel("Number of Investors", fontsize=12)
plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()

# Save chart
plt.savefig(
    "reports/investor_age_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Investor age distribution chart generated successfully!")