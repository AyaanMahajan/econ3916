# Week 11 — Credit Card Default Modeling

Ayaan Mahajan | ECON 3916

I compare logistic regression and random forest on the same UCI dataset used in Week 10. I use an 80/20 stratified split with random_state=42 and five-fold cross-validation on the training set. Random forest has higher test average precision (0.552 vs 0.492). Feature importance is predictive, not causal.

## Run
Keep the CSV next to the notebook. Open the notebook and run all cells to reproduce the results.

For the dashboard, run in this folder:

```bash
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```

The dashboard reads the saved `model_results.csv`. The app has not been run or deployed in this environment; add a screenshot of it running or its deployed URL for submission.

Data: https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients

Repository: https://github.com/AyaanMahajan/econ3916
