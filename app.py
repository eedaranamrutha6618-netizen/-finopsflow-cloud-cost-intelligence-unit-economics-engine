import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="FinOpsFlow",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ FinOpsFlow")
st.subheader("Cloud Cost Intelligence & Unit Economics Engine")

st.write("Welcome to your cloud cost monitoring dashboard!")

data = pd.DataFrame({
    "Service": ["EC2", "S3", "RDS", "Lambda"],
    "Cost": [450, 150, 300, 100]
})

col1, col2 = st.columns(2)

col1.metric("Total Cloud Cost", "$1,000")
col2.metric("Cloud Services", "4")

st.subheader("Cloud Spending Analysis")

fig = px.bar(
    data,
    x="Service",
    y="Cost",
    title="Cloud Cost by Service"
)

st.plotly_chart(fig, use_container_width=True)

st.success("FinOpsFlow application initialized successfully!")
