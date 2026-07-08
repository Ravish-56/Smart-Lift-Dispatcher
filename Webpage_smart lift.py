import streamlit as st
import pandas as pd
import numpy as np
import altair as alt

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(page_title="Smart Lift AI Dispatcher", layout="wide", initial_sidebar_state="expanded")

# ==========================================
# SIDEBAR: INTRODUCTION, INNOVATIONS & TECH STACK
# ==========================================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2633/2633881.png", width=80) # Placeholder lift icon
    st.title("Smart Lift AI")
    st.markdown("*Next-Gen Elevator Dispatch System*")
    
    st.header("📖 Project Intro")
    st.info(
        "A computer vision-based smart elevator dispatcher that eliminates physical contact "
        "and optimizes routing using hand gesture recognition and AI agent logic."
    )

    st.header("💡 Key Innovations")
    st.markdown("""
    * **100% Hygiene (Touchless):** Zero physical button interaction required, preventing cross-contamination.
    * **Auto-Sense Proximity:** Sensors detect waiting passengers and pre-stage elevators at high-traffic floors.
    * **Energy Efficient AI Routing:** Calculates the most power-saving dispatch routes dynamically.
    * **Hydro-Electric Power Backup:** Innovative dual-power fail-safe utilizing water and electrical reserves during grid failures.
    """)

    st.header("⚙️ Tools & Requirements")
    st.code("""
    - Python 3.9+
    - OpenCV (cv2)
    - MediaPipe (Hand Tracking)
    - Streamlit (Web Dashboard)
    - SQLite (Database)
    - Pandas & Altair (Analytics)
    """, language='markdown')

# ==========================================
# MAIN DASHBOARD: ANALYTICS COMMAND CENTER
# ==========================================
st.title("📊 Analytics Command Center")
st.markdown("Monitor real-time elevator usage, efficiency metrics, and traffic distribution.")

# --- TOP METRICS ROW ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Current Efficiency", "94%", "+12% vs Legacy")
col2.metric("Avg Wait Time", "18 sec", "-42 sec")
col3.metric("Energy Saved (Daily)", "4.2 kWh", "+1.1 kWh")
col4.metric("Active Sensors", "Online", "System Normal")

st.divider()

# --- INTERACTIVE SLIDER ---
st.subheader("Interactive Traffic Filters")
time_filter = st.slider("Select Time Range (Hours)", 0, 23, (6, 20), format="%d:00")

# --- MOCK DATA GENERATION (Simulating Database) ---
# Generating realistic random data for the charts based on the slider
np.random.seed(42)
hours_selected = time_filter - time_filter

# Floor Usage Data (Floors 1 to 10)
floors = [f"Floor {i}" for i in range(1, 11)]
floor_traffic = np.random.randint(50, 500, size=10)
df_floors = pd.DataFrame({"Floor": floors, "Passenger Count": floor_traffic})

# Peak Hours Data
hours = list(range(time_filter, time_filter + 1))
traffic_volume = [abs(np.sin(h/4) * 100) + np.random.randint(10, 50) for h in hours] # Simulating rush hours
df_time = pd.DataFrame({"Hour of Day": hours, "Traffic Volume": traffic_volume})

# --- CHARTS SECTION ---
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.subheader("🏢 Most Frequented Floors (1-10)")
    # Interactive Bar Chart using Altair
    floor_chart = alt.Chart(df_floors).mark_bar(color='#4CAF50', cornerRadiusTopLeft=3, cornerRadiusTopRight=3).encode(
        x=alt.X('Floor', sort=None),
        y='Passenger Count',
        tooltip=['Floor', 'Passenger Count']
    ).interactive()
    st.altair_chart(floor_chart, use_container_width=True)

with col_chart2:
    st.subheader("⏱️ Peak Time Analysis")
    # Area Chart for Traffic
    time_chart = alt.Chart(df_time).mark_area(
        line={'color':'#1f77b4'},
        color=alt.Gradient(
            gradient='linear',
            stops=[alt.GradientStop(color='#1f77b4', offset=0),
                   alt.GradientStop(color='rgba(255,255,255,0)', offset=1)],
            x1=1, x2=1, y1=1, y2=0
        )
    ).encode(
        x='Hour of Day:O',
        y='Traffic Volume:Q',
        tooltip=['Hour of Day', 'Traffic Volume']
    ).interactive()
    st.altair_chart(time_chart, use_container_width=True)

# ==========================================
# COMPARISON SECTION
# ==========================================
st.divider()
st.subheader("⚖️ Comparative Analysis: Traditional vs Smart Lift")

comparison_data = {
    "Feature": ["Interface", "Dispatch Logic", "Energy Usage", "Hygiene", "Emergency Power"],
    "Traditional Lift": ["Physical Buttons", "First-Come-First-Serve", "High (Unoptimized)", "Low (Touch points)", "Standard Generator"],
    "Smart Lift AI": ["Computer Vision / Gestures", "AI Optimized Routing", "Optimized / Low", "100% Touchless", "Hydro-Electric Dual Backup"]
}

df_comp = pd.DataFrame(comparison_data)

# Using Streamlit's native dataframe visualization with some styling
st.dataframe(
    df_comp, 
    use_container_width=True, 
    hide_index=True,
    column_config={
        "Smart Lift AI": st.column_config.TextColumn("Smart Lift AI 🌟"),
    }
)