import streamlit as st
import pandas as pd
from datetime import datetime

# These use the same numbered-file import trick your original backend used,
# since Python module names can't start with digits.


st.set_page_config(page_title="SOC Assistant", layout="wide")

st.title("🛡️ SOC Assistant")
st.caption("AI-assisted log analysis, threat detection, and incident triage")

# --- Top stats row ---
try:
    df = pd.read_csv("data/sample_logs.csv")
    total_logs = len(df)
    unique_ips = df["ip"].nunique()
except FileNotFoundError:
    total_logs, unique_ips = 0, 0

col1, col2, col3 = st.columns(3)
col1.metric("Total Logs", total_logs)
col2.metric("Known IPs", unique_ips)

# --- Run scan ---
if st.button("▶ Run Security Scan", type="primary"):
    st.write("Button clicked")

    detector = __import__("4_anomaly_detector")
    st.write("Detector imported")

    detect_anomalies = detector.detect_anomalies

    try:
        ai_analyst = __import__("5_ai_analyst")
        st.write("AI analyst imported")
    except Exception as e:
        st.exception(e)
        st.stop()

    get_explanation = ai_analyst.get_explanation

    with st.spinner("Detecting anomalies..."):
        raw_events = detect_anomalies()

    st.write(raw_events)

incidents = st.session_state.get("incidents", [])
col3.metric("Active Alerts", len(incidents))

if "scan_time" in st.session_state:
    st.caption(f"Last scan: {st.session_state['scan_time']}")

st.divider()

# --- Incident list ---
if not incidents:
    st.info("No scan run yet. Click 'Run Security Scan' above to analyze current logs.")
else:
    for i, incident in enumerate(incidents, 1):
        with st.container(border=True):
            st.markdown(f"**Incident {i}**")
            st.text(incident["event"])
            st.markdown(incident["analysis"])