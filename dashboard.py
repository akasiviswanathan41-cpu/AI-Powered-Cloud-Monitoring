import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

st.set_page_config(
    page_title="AI Cloud Monitoring",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ AI-Powered Cloud Monitoring Dashboard")
st.caption("AWS EC2 Infrastructure Monitoring with Claude Haiku 4.5")

API_URL = "http://127.0.0.1:5000"

if st.button("Refresh Monitoring Data"):
    st.rerun()

try:
    response = requests.get(f"{API_URL}/health", timeout=10)
    response.raise_for_status()
    metrics = response.json()

    cpu = metrics["cpu_usage"]
    memory = metrics["memory_usage"]
    disk = metrics["disk_usage"]

    st.subheader("Live EC2 Server Metrics")

    col1, col2, col3 = st.columns(3)

    col1.metric("CPU Usage", f"{cpu}%")
    col2.metric("Memory Usage", f"{memory}%")
    col3.metric("Disk Usage", f"{disk}%")

    st.subheader("Resource Utilization")

    def create_gauge(title, value):
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=value,
            title={"text": title},
            gauge={
                "axis": {"range": [0, 100]},
                "threshold": {
                    "line": {"color": "red", "width": 4},
                    "value": 90
                }
            }
        ))
        fig.update_layout(height=250)
        return fig

    col1, col2, col3 = st.columns(3)

    col1.plotly_chart(create_gauge("CPU", cpu), width="stretch")
    col2.plotly_chart(create_gauge("Memory", memory), width="stretch")
    col3.plotly_chart(create_gauge("Disk", disk), width="stretch")

    st.write("Last Updated:", metrics["timestamp"])

    st.divider()

    st.subheader("🤖 AI Infrastructure Analysis")

    if st.button("Generate AI Analysis"):
        with st.spinner("Claude Haiku 4.5 is analyzing server metrics..."):
            ai_response = requests.get(
                f"{API_URL}/ai-analysis",
                timeout=120
            )
            ai_response.raise_for_status()

            report = ai_response.json()["ai_analysis"]

            st.markdown(report)

except requests.RequestException as error:
    st.error(f"Cannot connect to Flask API: {error}")
