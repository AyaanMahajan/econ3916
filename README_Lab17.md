# Classification: When 90% Accurate Is Worthless

## Objective
I wanted to see why accuracy can be misleading when defaults are rare and how choosing a better threshold can reduce lending costs.

## Methodology
- Used 6,000 simulated loan applications and split them into training and test data.
- Fitted logistic regression and compared it with a rule that approves everyone.
- Interpreted coefficients using log-odds and odds ratios.
- Compared precision and recall at six thresholds.
- Used cross-validation on the training data to choose the lowest-cost threshold.
- Wrote and tested `precision_recall_at()`.
- Checked calibration and compared the original model with a balanced model.

## Key Findings
- The default rate was 9.6%. Both the baseline and logistic regression had 90.4% accuracy at the 0.5 threshold, but the model predicted zero defaults.
- One more prior default multiplied the odds of default by 1.63. The change in probability depended on the starting risk.
- The cost-minimizing threshold was 0.121, close to the closed-form threshold of 0.118.
- The test cost was $944 per applicant at the chosen threshold, compared with $1,147 at 0.5.
- At the closed-form threshold, precision was 0.181 and recall was 0.477.
- The original probabilities were reasonably well calibrated. The balanced model overestimated default risk and cost slightly more at its selected threshold.
