import streamlit as st
import json
from ops import ROOT, report, agent

st.title("OpsAI • Incident review")
st.caption("Offline practice • simulated metrics • synthetic logs only")
host = st.selectbox("Host", ["api", "db"])
upload = st.file_uploader("Optional UTF-8 sample", type=["log", "txt"])
if upload is not None and upload.size > 100000:
    st.error("Use a sample below 100 KB.")
    st.stop()
text = upload.getvalue().decode("utf-8", errors="replace") if upload is not None else (ROOT / "application.log").read_text()
logs = st.text_area("Review evidence", text)
data = report(logs, host)
st.json(data)
st.download_button("Download report", json.dumps(data, indent=2), "incident.json", "application/json")
st.write(agent(st.text_input("Try health db", "health api")))
