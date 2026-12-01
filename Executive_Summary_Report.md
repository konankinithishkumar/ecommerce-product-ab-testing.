# A/B Test Summary

## Question

Did the new e-commerce landing page improve conversion compared with the old page?

## Data checks

- Raw records: 294,478
- Mismatched group/page records: 3,963
- Duplicate user records removed: 3,779
- Final users: 286,736

The final control and treatment groups were almost exactly 50:50.

## Results

| Metric | Control | Treatment |
|---|---:|---:|
| Users | 143,361 | 143,375 |
| Conversions | 17,340 | 17,221 |
| Conversion rate | 12.095% | 12.011% |

The treatment conversion rate was about **0.084 percentage points lower** than control, or about **0.70% lower relative to control**.

The two-sample z-test gave:

- Z-statistic: -0.6922
- p-value: 0.4888
- 95% CI for treatment minus control: approximately -0.323 to +0.154 percentage points

## Recommendation

The p-value is greater than 0.05, so I do not have enough evidence to say that the new page improves conversion.

I would **not roll out the new page based on this experiment**. A follow-up test could be useful if there is a clear product reason to expect an improvement.

## What this project demonstrates

The main point of the project is the order of the analysis:

1. Check the experiment data.
2. Remove assignment/page mismatches.
3. Make sure each user is counted once.
4. Check the traffic split.
5. Compare conversion rates.
6. Run the hypothesis test.
7. Use the result to make a business decision.

The analysis is based on a reproducible experiment dataset and is intended to demonstrate the A/B testing workflow. It is not customer data from a real company.
