import streamlit as st
import requests

# Flask API endpoint (running in Ubuntu VM)
API_URL = "http://127.0.0.1:8080/predict"

st.set_page_config(page_title="AI-Powered 5G Fault Prediction", page_icon="SI", layout="centered")
st.title(" AI-Powered 5G Fault Prediction Dashboard")
st.markdown("Now connected live to Flask backend for real-time predictions!")

# User input sliders
latency = st.slider("Latency (ms)", 0, 200, 50)
throughput = st.slider("Throughput (Mbps)", 0, 300, 100)
packet_loss = st.slider("Packet Loss (%)", 0.0, 5.0, 0.5)
rsrp = st.slider("RSRP (dBm)", -120, -60, -90)
rsrq = st.slider("RSRQ (dB)", -20, 0, -10)
jitter = st.slider("Jitter (ms)", 0.0, 10.0, 1.5)

# Predict button
if st.button(" Predict Fault"):
    data = {
        "latency": latency,
        "throughput": throughput,
        "packet_loss": packet_loss,
        "rsrp": rsrp,
        "rsrq": rsrq,
        "jitter": jitter
    }
    try:
        response = requests.post(API_URL, json=data)
        result = response.json()
        if result["fault_detected"]:

            st.error(f"Fault Detected! Status: {result['status']}")

        else:

            st.success(f"{result['status']}")

    except Exception as e:

        st.warning("Could not connect to Flask API.")

        st.text(e)



st.markdown("---")

st.caption("Developed by Uma| Real-time AI Fault Prediction System")


