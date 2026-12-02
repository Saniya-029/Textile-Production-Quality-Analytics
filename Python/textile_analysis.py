
import pandas as pd
import matplotlib.pyplot as plt

# Load the textile dataset
file_path = "../Dataset/textile_dataset.csv"
df = pd.read_csv(file_path)

print("Original dataset shape:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())

# Remove summary rows to avoid double counting
df = df[
    df["Previous_pdn"].notna()
    & (
        df["Previous_pdn"].astype(str).str.strip().str.upper()
        != "TOTAL"
    )
].copy()

# Convert important columns to numeric
df["Total_pdn_m/c"] = pd.to_numeric(
    df["Total_pdn_m/c"], errors="coerce"
)

df["Rej_and_cut_Piece"] = pd.to_numeric(
    df["Rej_and_cut_Piece"], errors="coerce"
)

# Remove rows with missing production or rejection values
df = df.dropna(
    subset=["Total_pdn_m/c", "Rej_and_cut_Piece"]
)

# Calculate rejection rate
df["Rejection_Rate"] = (
    df["Rej_and_cut_Piece"] / df["Total_pdn_m/c"] * 100
)

print("\nCleaned dataset shape:", df.shape)

# Overall analysis
total_production = df["Total_pdn_m/c"].sum()
total_rejection = df["Rej_and_cut_Piece"].sum()
overall_rejection_rate = (
    total_rejection / total_production * 100
)

print("\n--- Overall Textile Production Analysis ---")
print(f"Total Production: {total_production:,.0f}")
print(f"Total Rejection: {total_rejection:,.0f}")
print(f"Overall Rejection Rate: {overall_rejection_rate:.2f}%")


# Monthly production and rejection analysis
monthly = df.groupby("Month", sort=False).agg(
    Production=("Total_pdn_m/c", "sum"),
    Rejection=("Rej_and_cut_Piece", "sum")
)

monthly["Rejection_Rate"] = (
    monthly["Rejection"] / monthly["Production"] * 100
)

print("\n--- Monthly Analysis ---")
print(monthly.round(2))

# Save monthly analysis to CSV
monthly.to_csv("../Dataset/monthly_analysis.csv")

# Chart 1: Monthly Production
plt.figure(figsize=(10, 5))
monthly["Production"].plot(kind="bar")
plt.title("Monthly Textile Production")
plt.xlabel("Month")
plt.ylabel("Production")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../Screenshots/monthly_production.png", dpi=300)
plt.show()

# Chart 2: Monthly Rejection Rate
plt.figure(figsize=(10, 5))
monthly["Rejection_Rate"].plot(kind="bar")
plt.title("Monthly Rejection Rate")
plt.xlabel("Month")
plt.ylabel("Rejection Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../Screenshots/monthly_rejection_rate.png", dpi=300)
plt.show()

# Construction-wise production and quality analysis
construction = df.groupby("Construction").agg(
    Production=("Total_pdn_m/c", "sum"),
    Rejection=("Rej_and_cut_Piece", "sum")
)

construction["Rejection_Rate"] = (
    construction["Rejection"] / construction["Production"] * 100
)

# Keep constructions with production greater than zero
construction = construction[construction["Production"] > 0]

# Top 10 constructions by rejection rate
top_rejection = construction.sort_values(
    "Rejection_Rate", ascending=False
).head(10)

print("\n--- Top 10 Constructions by Rejection Rate ---")
print(top_rejection.round(2))

# Save construction analysis
construction.to_csv("../Dataset/construction_analysis.csv")

# Plot top 10 constructions by rejection rate
plt.figure(figsize=(12, 6))
top_rejection["Rejection_Rate"].plot(kind="bar")
plt.title("Top 10 Fabric Constructions by Rejection Rate")
plt.xlabel("Fabric Construction")
plt.ylabel("Rejection Rate (%)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(
    "../Screenshots/construction_rejection_rate.png",
    dpi=300
)
plt.show()