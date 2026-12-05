# Regularization: Buying Bias to Sell Variance

## Objective
I wanted to see how LASSO and Ridge help reduce overfitting when there are more predictors than training observations.

## Methodology
- Simulated 150 observations with 200 predictors, only 5 of which had true nonzero coefficients.
- Used 105 training rows to fit OLS, LASSO and Ridge.
- Plotted the LASSO coefficient path and used five-fold cross-validation to choose the penalty.
- Compared the selected variables with the known true predictors.
- Compared the models using two highly correlated predictors and tested the effect of changing a predictor's scale.

## Key Findings
- OLS had a test MSE of 12.9587, Ridge had 10.1128, and LASSO had 1.4219.
- All five true predictors entered the LASSO path by step 6. The first noise variable entered at step 17.
- Cross-validation selected lambda = 0.1995 with a CV MSE of 1.5502.
- LASSO selected all five true predictors and 11 noise predictors.
- For the near-duplicate variables, LASSO used coefficients of 4.462 and 0.000, while Ridge used 1.618 and 1.609.
- Both rounds of the cross-validation loop check matched the reference results on both penalty grids.

Overall, LASSO performed best on the original sparse design because it removed many irrelevant predictors instead of trying to fit every variable.
