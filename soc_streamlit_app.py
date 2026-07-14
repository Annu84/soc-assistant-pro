import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="SOC Assistant", layout="wide")

st.title("🛡️ SOC Assistant")
st.caption("AI-assisted log analysis, threat detection, and incident triage")

# ---------- Top stats ----------
try:
    df = pd.read_csv("data/sample_logs.csv")
    total_logs = len(df)
    unique_ips = df["ip"].nunique()
except FileNotFoundError:
    total_logs = 0
    unique_ips = 0

col1, col2, col3 = st.columns(3)

col1.metric("Total Logs", total_logs)
col2.metric("Known IPs", unique_ips)

# ---------- Scan Button ----------
if st.button("▶ Run Security Scan", type="primary"):

    try:
        detector = __import__("4_anomaly_detector")
        detect_anomalies = detector.detect_anomalies

        ai_analyst = __import__("5_ai_analyst")
        get_explanation = ai_analyst.get_explanation

        with st.spinner("Scanning logs and generating AI analysis..."):

            raw_events = detect_anomalies()

            incidents = []

            for event in raw_events:

                explanation = get_explanation(event)

                incidents.append({
                    "event": event,
                    "analysis": explanation
                })

            st.session_state["incidents"] = incidents
            st.session_state["scan_time"] = datetime.now().strftime("%H:%M:%S")

    except Exception as e:
        st.error(f"Error: {e}")
        st.exception(e)

incidents = st.session_state.get("incidents", [])

col3.metric("Active Alerts", len(incidents))

if "scan_time" in st.session_state:
    st.caption(f"Last scan: {st.session_state['scan_time']}")

st.divider()

# ---------- Results ----------
if not incidents:
    st.info("No scan run yet. Click 'Run Security Scan' above to analyze current logs.")
else:
    for i, incident in enumerate(incidents, start=1):
        with st.container(border=True):
            st.markdown(f"### Incident {i}")
            st.code(incident["event"])
            st.markdown(incident["analysis"])