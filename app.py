import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
import time
import random

# --- Streamlit Page Config ---
st.set_page_config(page_title="MarEye Dashboard", layout="wide")

# --- Sidebar Navigation ---
st.sidebar.title("🌊 MarEye Dashboard")
page = st.sidebar.radio("Navigate", ["🏠 Home", "🚁 Drones", "🗑️ MarBins", "🌐 Smart Buoys", "📢 Authorities", "📝 Notes"])

# --- Helper Functions ---
def kpi_card(label, value, color="blue"):
    st.markdown(f"""
        <div style='padding:15px; border-radius:15px; background-color:{color}; color:white; text-align:center;'>
            <h3 style='margin:0;'>{value}</h3>
            <p style='margin:0;'>{label}</p>
        </div>
    """, unsafe_allow_html=True)

def battery_status(level):
    color = "green" if level > 50 else "orange" if level > 20 else "red"
    return f"<span style='color:{color}; font-weight:bold;'>{level}%</span>"

# --- Pages ---
if page == "🏠 Home":
    st.title("🌊 Welcome to MarEye")
    st.markdown("AI-powered Marine Pollution Monitoring & Response System")
    st.image("https://cdn-icons-png.flaticon.com/512/616/616408.png", width=150)
    st.success("Use the sidebar to navigate through the dashboard.")

elif page == "🚁 Drones":
    st.header("🚁 Drone Monitoring")

    col1, col2, col3 = st.columns(3)
    with col1:
        kpi_card("Active Drones", "5", "#1E90FF")
    with col2:
        kpi_card("Detections Today", "12", "#FF6347")
    with col3:
        kpi_card("Average Battery", "76%", "#32CD32")

    st.subheader("📡 Drone Radar")
    # Demo random scatter plot for drone positions
    df = pd.DataFrame({"x": np.random.rand(10), "y": np.random.rand(10), "Drone": [f"D{i}" for i in range(10)]})
    fig = px.scatter(df, x="x", y="y", text="Drone", size=[15]*10, color_discrete_sequence=["#1E90FF"])
    fig.update_traces(textposition="top center")
    st.plotly_chart(fig, use_container_width=True)

elif page == "🗑️ MarBins":
    st.header("🗑️ Smart MarBins")

    col1, col2 = st.columns(2)
    with col1:
        fill = random.randint(10, 100)
        st.metric("Fill Level", f"{fill}%", delta=f"{fill-50}% vs. avg")
    with col2:
        bat = random.randint(10, 100)
        st.markdown(f"Battery Status: {battery_status(bat)}", unsafe_allow_html=True)

    st.subheader("MarBin Radar")
    df = pd.DataFrame({"x": np.random.rand(8), "y": np.random.rand(8), "Bin": [f"M{i}" for i in range(8)]})
    fig = px.scatter(df, x="x", y="y", text="Bin", size=[18]*8, color_discrete_sequence=["#32CD32"])
    fig.update_traces(textposition="top center")
    st.plotly_chart(fig, use_container_width=True)

elif page == "🌐 Smart Buoys":
    st.header("🌐 Smart Buoy Sensors")

    metrics = {
        "pH Level": round(random.uniform(6.5, 8.5), 2),
        "Salinity (ppt)": round(random.uniform(28, 36), 2),
        "Turbidity (NTU)": round(random.uniform(1, 5), 2),
        "Temperature (°C)": round(random.uniform(20, 30), 1)
    }

    cols = st.columns(len(metrics))
    for (label, value), col in zip(metrics.items(), cols):
        col.metric(label, value)

    st.subheader("Sensor Readings Over Time")
    time_series = pd.DataFrame({
        "time": pd.date_range(start="2025-01-01", periods=20, freq="T"),
        "pH": np.random.uniform(6.8, 8.2, 20),
        "Turbidity": np.random.uniform(1, 4, 20)
    })
    fig = px.line(time_series, x="time", y=["pH", "Turbidity"], markers=True)
    st.plotly_chart(fig, use_container_width=True)

elif page == "📢 Authorities":
    st.header("📢 Report to Authorities")

    with st.form("report_form"):
        name = st.text_input("Name")
        org = st.text_input("Organization")
        issue = st.text_area("Issue Description")
        urgent = st.selectbox("Urgency", ["Low", "Medium", "High"])
        submitted = st.form_submit_button("Submit Report")

        if submitted:
            st.success("✅ Report submitted successfully. Thank you!")

elif page == "📝 Notes":
    st.header("📝 Additional Notes")
    st.write("This tab can store requirements, documentation, or extra logs.")
