import streamlit as st
from .loaders import load_all_metrics
from .charts import coverage_bar, pass_fail_stack

st.set_page_config(page_title="AI Test Dashboard", layout="wide")
st.title("AI Generated Unit Test Evaluation Dashboard")

df = load_all_metrics("experiments")

st.subheader("Experiment runs")
if df.empty:
    st.info("No experiment metrics found in experiments/ yet. Run the pipeline to generate data.")
else:
    st.dataframe(df)

st.subheader("Charts")
fig_cov = coverage_bar(df)
if fig_cov:
    st.plotly_chart(fig_cov)
else:
    st.write("Coverage data not available")

fig_pf = pass_fail_stack(df)
if fig_pf:
    st.plotly_chart(fig_pf)
else:
    st.write("Pass/fail data not available")
