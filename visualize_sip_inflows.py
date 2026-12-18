import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Load the dataset
df = pd.read_csv("reports/monthly_sip_inflows_analysis.csv")

# Convert month column to datetime
df["month"] = pd.to_datetime(df["month"])

# Sort data chronologically
df = df.sort_values("month")

# Create the chart
plt.figure(figsize=(13, 6))

plt.plot(
    df["month"],
    df["sip_inflow_crore"],
    linewidth=2,
    marker="o",
    markersize=3,
    label="Monthly SIP Inflows"
)

# Chart formatting
plt.title("Monthly SIP Inflows Trend", fontsize=16, fontweight="bold")
plt.xlabel("Month", fontsize=12)
plt.ylabel("SIP Inflows (₹ Crore)", fontsize=12)

plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()

# Format dates on X-axis
plt.gca().xaxis.set_major_locator(mdates.MonthLocator(interval=6))
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))

plt.xticks(rotation=45)
plt.tight_layout()

# Save chart
plt.savefig(
    "reports/monthly_sip_inflows.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Chart saved successfully!")