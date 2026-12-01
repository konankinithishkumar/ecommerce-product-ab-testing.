# E-Commerce A/B Testing & Conversion Analysis

This project analyzes an e-commerce A/B test to understand whether a new webpage design improves user conversion.

The main focus was on making sure the data was reliable before comparing the control and treatment groups, and then using statistical testing to decide whether the observed difference was actually meaningful.

## What I did

- Cleaned the experiment data and checked for assignment/landing-page mismatches.
- Removed duplicate users so that each user contributed only one observation.
- Checked whether users were distributed correctly between the control and treatment groups using a Chi-Square test (SRM check).
- Compared conversion rates using a two-sample proportion Z-test.
- Calculated a 95% confidence interval for the difference in conversion rates.
- Looked at daily conversion rates to see whether the overall result was consistent over the experiment period.
- Summarized the results from a business decision perspective.

## Key Results

- Raw dataset: **294K+ sessions**
- Assignment/landing-page mismatches removed: **3,963**
- Duplicate users removed: **3,779**
- Final users analyzed: **286K+**
- SRM test: **p ≈ 0.98**
- Conversion test: **p ≈ 0.49**
- Control conversion: **~12.10%**
- Treatment conversion: **~12.01%**

The treatment group did not show a statistically significant improvement in conversion. Based on the analysis, there wasn't enough evidence to recommend adopting the new design purely on conversion performance.

## Project Structure

```text
├── data/
│   └── ab_data.csv
├── ab_test_pipeline.py
├── ab_testing_analysis.ipynb
├── ab_testing_queries.sql
├── generate_dataset.py
└── Executive_Summary_Report.md
```

## Tools Used

**Python, Pandas, NumPy, Matplotlib, Seaborn, MySQL, Statsmodels**

## Main Takeaway

The important part of the analysis was not just comparing two conversion percentages. I first checked whether the experiment data was clean and whether the control and treatment groups were properly formed. Only after those checks did I perform the statistical test and make the final recommendation.
