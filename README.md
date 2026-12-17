# Credit Card Default Prediction — ECON 3916

Ayaan Mahajan | ECON 3916

I compare logistic regression and random forest using the UCI credit card default dataset. I use an 80/20 stratified split with random_state=42 and five-fold cross-validation on the training set. Random forest has higher test average precision (0.552 vs 0.492). Feature importance is predictive, not causal.

## Project links
- [Streamlit dashboard](https://ayaan-credit-defaults.streamlit.app/)
- [GitHub repository](https://github.com/AyaanMahajan/econ3916)
- [Dataset](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients)

## Run locally
Keep the CSV next to the notebook. Open the notebook and run all cells to reproduce the results.

```bash
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```

The dashboard reads the saved model results. This project uses historical Taiwan credit card data from 2005 and is intended for educational analysis, not automated lending decisions.
