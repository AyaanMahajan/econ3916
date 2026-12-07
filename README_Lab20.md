# Decomposing Economic Time Series

## Objective
I wanted to separate trend, seasonality and shocks in economic data and see when a series is stationary.

## Methodology
- Used downloaded FRED data for retail sales, real GDP and Boston home prices.
- Ran classical multiplicative decomposition and STL on log retail sales.
- Used ADF and KPSS tests on GDP levels and first differences.
- Compared structural breaks using an RBF cost and different penalties.
- Built and tested `seasonal_index()` using pandas.

## Key findings
- Retail sales had 322 months. December had a seasonal factor of 1.1465 and February was lowest at 0.8885.
- The classical residual standard deviation was 0.0204, compared with 0.0236 for STL.
- GDP was non-stationary in levels but stationary after first differencing.
- At penalty 1, the RBF break dates were April 1991, January 2000, January 2020 and April 2021.
- My seasonal index matched the library results. December's factor fell from 1.1637 in 2000–2009 to 1.1274 in 2015–2024.
- Boston home prices rose faster after 2020.

## Running the notebook
The local run used the supplied FRED CSVs. The `ruptures` package was unavailable locally, so the break calculations used exact RBF segmentation on the same candidate grid, not the pruned PELT library. In Colab, the setup installs `ruptures` and uses its PELT implementation. Keep the FRED ZIP alongside the notebook to reproduce the snapshot.
