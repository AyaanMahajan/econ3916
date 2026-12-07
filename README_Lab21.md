# Forecasting U.S. Inflation with ARIMA and Prophet

## Objective
I wanted to compare time-series forecasts for U.S. CPI and see how accurate ARIMA is against a naive forecast.

## Methodology
- Used FRED CPI data from January 1990 to July 2026, filled October 2025 by interpolation and took logs.
- Held out the last 24 months and used ACF, PACF and `auto_arima` on the training data.
- Checked residuals with the Ljung-Box test.
- Calculated MAE and MASE and wrote `expanding_mae()` for one-month forecasts.
- Included the Prophet forecasting code for a comparison on the same test period.

## Key findings
- ARIMA(0,1,2) was selected with an AIC of -3821.21.
- Ljung-Box p-values at lags 6, 12, 18 and 24 were 0.5790, 0.0033, 0.0013 and 0.0022. This suggests that some autocorrelation remains.
- ARIMA's 24-month MAE was 0.00342 and its MASE was 1.2617.
- The expanding ARIMA MAE was 0.001404, compared with 0.002835 for the naive one-month forecast.

## Verification status
Prophet could not be installed locally, so its results, the optional changepoint plot and the unemployment challenge are not verified. The instructor's original expanding-window check differed on the fourth test month (0.000314 vs 0.000311), but a separate check against fresh fits on the supplied data passed. Run the notebook in Colab with Prophet installed to complete verification. Keep the FRED ZIP alongside the notebook to reproduce the data snapshot.
