import streamlit as st
import pandas as pd
from pathlib import Path

st.title("Predicting Credit Card Defaults")
st.write("ECON 3916 | Week 11 model comparison")
results = pd.read_csv(Path(__file__).parent / "model_results.csv").set_index("Model")
st.subheader("Test set average precision")
st.bar_chart(results["Average precision"])
st.dataframe(results.round(3))
st.write("Higher average precision is better. Random forest scored highest in this comparison.")
st.caption("Historical Taiwan credit card data, 2005. Educational analysis, not a lending decision tool.")
