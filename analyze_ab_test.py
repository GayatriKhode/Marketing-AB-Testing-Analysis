from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "marketing_ab_test.csv"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# 1. Load the mock experiment data
data = pd.read_csv(DATA_FILE)

# 2. Validate the dataset and identify control/variant groups
required_columns = {"user_id", "group", "converted"}
if not required_columns.issubset(data.columns):
    raise ValueError(f"Dataset must contain: {required_columns}")
if not set(data["group"].unique()).issubset({"control", "variant"}):
    raise ValueError("Group values must be 'control' or 'variant'.")
if not set(data["converted"].dropna().unique()).issubset({0, 1}):
    raise ValueError("The converted column must contain only 0 or 1.")

control = data.loc[data["group"] == "control", "converted"]
variant = data.loc[data["group"] == "variant", "converted"]

if len(control) == 0 or len(variant) == 0:
    raise ValueError("Both control and variant groups must contain users.")

# 3. Calculate conversion rates
control_rate = control.mean()
variant_rate = variant.mean()
lift = ((variant_rate - control_rate) / control_rate * 100) if control_rate else 0

# 4. Apply an independent two-sample t-test to the 0/1 conversion outcomes
t_stat, p_value = ttest_ind(variant, control, equal_var=False)

alpha = 0.05
significant = p_value < alpha

# 5. Prepare a short report
summary = pd.DataFrame([
    {"Group": "Control", "Users": len(control), "Conversions": int(control.sum()),
     "Conversion Rate (%)": round(control_rate * 100, 2)},
    {"Group": "Variant", "Users": len(variant), "Conversions": int(variant.sum()),
     "Conversion Rate (%)": round(variant_rate * 100, 2)}
])
summary.to_csv(OUTPUT_DIR / "conversion_summary.csv", index=False)

plt.figure(figsize=(7, 5))
plt.bar(summary["Group"], summary["Conversion Rate (%)"])
plt.ylabel("Conversion rate (%)")
plt.title("Marketing A/B Test: Conversion Rates")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "conversion_rates.png", dpi=150)
plt.close()

if significant:
    significance_text = "The difference is statistically significant at the 5% level."
else:
    significance_text = "The difference is not statistically significant at the 5% level."

winner = "Variant" if variant_rate > control_rate else ("Control" if control_rate > variant_rate else "Neither group")

report = f"""A/B TEST ANALYSIS REPORT
========================

Experiment: Mock marketing campaign
Control users: {len(control)}
Variant users: {len(variant)}

RESULTS
-------
Control conversions: {int(control.sum())}
Control conversion rate: {control_rate * 100:.2f}%

Variant conversions: {int(variant.sum())}
Variant conversion rate: {variant_rate * 100:.2f}%

Relative lift of variant over control: {lift:.2f}%

STATISTICAL TEST
----------------
Test: Welch's independent two-sample t-test on binary conversion outcomes
t-statistic: {t_stat:.4f}
p-value: {p_value:.4f}
Significance level: {alpha}

Conclusion: {significance_text}
Higher observed conversion rate: {winner}

RECOMMENDATION
--------------
Use the result as a learning exercise. In a real campaign, confirm that users
were randomly assigned, the experiment ran long enough, and the sample size
was planned before making a business decision. A t-test on binary outcomes is
a simple classroom approach; a two-proportion test is often preferred for
conversion-rate experiments.
"""
(OUTPUT_DIR / "analysis_report.txt").write_text(report, encoding="utf-8")

print(summary.to_string(index=False))
print(f"\nT-statistic: {t_stat:.4f}")
print(f"P-value: {p_value:.4f}")
print(f"\n{significance_text}")
print(f"\nFiles saved in: {OUTPUT_DIR}")
