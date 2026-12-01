
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import chi2
from statsmodels.stats.proportion import proportions_ztest


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "ab_data.csv"
VIZ = ROOT / "visualizations"
VIZ.mkdir(exist_ok=True)


# Load data
print("Loading data...")
df = pd.read_csv(DATA)
print(f"Raw rows: {len(df):,}")


# Clean data
mismatch = (
    ((df["group"] == "control") & (df["landing_page"] == "new_page"))
    | ((df["group"] == "treatment") & (df["landing_page"] == "old_page"))
)

print(f"Mismatched records: {mismatch.sum():,}")
df = df[~mismatch].copy()

print(f"Duplicate user records: {df['user_id'].duplicated().sum():,}")
df = df.drop_duplicates("user_id").reset_index(drop=True)
print(f"Clean users: {len(df):,}")


# SRM
control = df[df["group"] == "control"]
treatment = df[df["group"] == "treatment"]

control_users = len(control)
treatment_users = len(treatment)

total_users = len(df)
expected_users = total_users / 2

chi_square = (
    (control_users - expected_users) ** 2 / expected_users
    + (treatment_users - expected_users) ** 2 / expected_users
)

srm_p_value = 1 - chi2.cdf(chi_square, df=1)

print("\nSRM check")
print(f"Control: {control_users:,}")
print(f"Treatment: {treatment_users:,}")
print(f"Chi-square: {chi_square:.4f}")
print(f"SRM p-value: {srm_p_value:.4f}")


# Conversion
control_conversions = control["converted"].sum()
treatment_conversions = treatment["converted"].sum()

control_rate = control["converted"].mean()
treatment_rate = treatment["converted"].mean()

absolute_difference = treatment_rate - control_rate
relative_lift = absolute_difference / control_rate * 100

print("\nConversion results")
print(f"Control: {control_conversions:,} / {control_users:,} = {control_rate * 100:.3f}%")
print(f"Treatment: {treatment_conversions:,} / {treatment_users:,} = {treatment_rate * 100:.3f}%")
print(f"Absolute difference: {absolute_difference * 100:.4f} percentage points")
print(f"Relative lift: {relative_lift:.2f}%")


# Hypothesis test
counts = [treatment_conversions, control_conversions]
sample_sizes = [treatment_users, control_users]

z_stat, p_value = proportions_ztest(counts, sample_sizes)

se = (
    treatment_rate * (1 - treatment_rate) / treatment_users
    + control_rate * (1 - control_rate) / control_users
) ** 0.5

ci_low = absolute_difference - 1.96 * se
ci_high = absolute_difference + 1.96 * se

print("\nHypothesis test")
print(f"Z-statistic: {z_stat:.4f}")
print(f"p-value: {p_value:.4f}")
print(f"95% CI: [{ci_low * 100:.4f}%, {ci_high * 100:.4f}%]")


# Recommendation
if p_value < 0.05 and treatment_rate > control_rate:
    recommendation = "Roll out the new page."
else:
    recommendation = "Do not roll out the new page based on this experiment."

print("\nRecommendation")
print(recommendation)


# Daily conversion
df["date"] = pd.to_datetime(df["timestamp"]).dt.date

daily = (
    df.groupby(["date", "group"])["converted"]
    .agg(["count", "sum"])
    .reset_index()
)

daily["conversion_rate"] = daily["sum"] / daily["count"] * 100

plt.figure(figsize=(10, 5))

for group in ["control", "treatment"]:
    data = daily[daily["group"] == group]
    plt.plot(
        data["date"],
        data["conversion_rate"],
        marker="o",
        label=group
    )

plt.xlabel("Date")
plt.ylabel("Conversion rate (%)")
plt.title("Daily Conversion Rate")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig(VIZ / "daily_conversion_trends.png", dpi=150)
plt.close()


# Conversion comparison
plt.figure(figsize=(7, 5))

plt.bar(
    ["Control", "Treatment"],
    [control_rate * 100, treatment_rate * 100]
)

plt.ylabel("Conversion rate (%)")
plt.title("Conversion Rate by Variant")
plt.tight_layout()
plt.savefig(VIZ / "conversion_rate_comparison.png", dpi=150)
plt.close()


# Traffic split
plt.figure(figsize=(7, 5))

plt.bar(
    ["Control", "Treatment"],
    [control_users, treatment_users]
)

plt.axhline(
    expected_users,
    linestyle="--",
    label="Expected 50:50"
)

plt.ylabel("Users")
plt.title("Experiment Traffic Split")
plt.legend()
plt.tight_layout()
plt.savefig(VIZ / "traffic_srm_distribution.png", dpi=150)
plt.close()

print("\nCharts saved in visualizations/.")