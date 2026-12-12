# Marketing A/B Test Analysis

## Project objective
Analyze a mock marketing experiment by comparing a **control** group with a **variant** group.

## What this project does
1. Loads the mock dataset.
2. Identifies the control and variant groups.
3. Calculates the conversion rate for each group.
4. Applies an independent two-sample t-test to assess statistical significance.
5. Creates a short text report, a CSV summary, and a bar chart.

## Dataset
`data/marketing_ab_test.csv`

- `user_id`: anonymous mock user ID
- `group`: `control` or `variant`
- `converted`: `1` means the user converted; `0` means the user did not convert

This is synthetic practice data, not real customer information.

## Requirements
- Python 3.9 or later
- pandas
- matplotlib
- scipy

## How to run (VS Code / terminal)
Open this project folder in VS Code. In the terminal, run:

```bash
python -m pip install -r requirements.txt
python analyze_ab_test.py
```

If `python` does not work on Windows, try `py` instead:

```bash
py -m pip install -r requirements.txt
py analyze_ab_test.py
```

## Output files
After running the script, open the `output` folder:
- `conversion_summary.csv` — users, conversions, and conversion rates
- `conversion_rates.png` — comparison chart
- `analysis_report.txt` — findings and conclusion

## Important note
The project uses a t-test on 0/1 conversion outcomes because that is what the task asks for. For real-world conversion-rate experiments, a two-proportion test is often more appropriate. Statistical significance does not automatically mean a result is commercially important.
