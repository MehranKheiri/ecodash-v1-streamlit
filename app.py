import streamlit as st
import pandas as pd
import plotly.express as px
from calculator import calculate_transparency_score, calculate_carbon_footprint
from demo_data import get_initial_current_data

st.set_page_config(page_title="EcoDash Platform", page_icon="🌱", layout="wide")

# Initialize session state for data
if 'current_data' not in st.session_state:
    st.session_state.current_data = get_initial_current_data()

st.title("🌱 EcoDash Platform")

# Create Tabs
tab_public, tab_admin = st.tabs(["📊 Public Dashboard", "⚙️ Data Entry (Admin)"])

# -----------------
# PUBLIC DASHBOARD
# -----------------
with tab_public:
    st.header("Qafqaz Cement - Public Transparency Report")
    
    score = calculate_transparency_score(st.session_state.current_data)
    footprint = calculate_carbon_footprint(st.session_state.current_data)
    recyc_rate = st.session_state.current_data['recycling_rate']
    water = st.session_state.current_data['water_m3']
    
    # CSS to style metrics similar to screenshot
    st.markdown("""
        <style>
            .metric-val { font-size: 3rem; font-weight: 800; line-height: 1.2; }
            .metric-label { font-size: 1rem; color: #a1a1aa; font-weight: 600; margin-bottom: 0.5rem; }
            .high-pill { background-color: #064e3b; color: #34d399; padding: 0.2rem 0.6rem; border-radius: 9999px; font-size: 0.8rem; font-weight: bold; }
        </style>
    """, unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<div class="metric-label">Transparency Score</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="metric-val">{score}/100</div>', unsafe_allow_html=True)
        st.markdown('<span class="high-pill">↑ High</span>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="metric-label">Total Carbon Footprint</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="metric-val">{footprint:,.0f} tons</div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="metric-label">Recycling Rate</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="metric-val">{recyc_rate}%</div>', unsafe_allow_html=True)
    with col4:
        st.markdown('<div class="metric-label">Water Usage</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="metric-val">{water:,.0f} m³</div>', unsafe_allow_html=True)
        
    st.markdown("---")
    st.header("12-Month Environmental Trends")
    
    # Generate mock 12-month data based on current footprint and waste
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    co2_data = [25000, 22000, 24000, 25500, 23200, 24800, 23500, 25200, 25500, 25800, 22000, 24000]
    waste_data = [1100, 800, 1050, 1030, 1140, 840, 850, 960, 980, 1060, 980, 970]
    
    df_trends = pd.DataFrame({
        "Month": months,
        "CO2 Emissions (tons)": co2_data,
        "Waste (tons)": waste_data
    })
    
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        st.subheader("CO2 Emissions Over Time")
        fig_co2 = px.line(df_trends, x="Month", y="CO2 Emissions (tons)", markers=True)
        fig_co2.update_layout(margin=dict(l=0, r=0, t=20, b=0), xaxis_title="Month", yaxis_title="CO2 Emissions (tons)")
        st.plotly_chart(fig_co2, use_container_width=True)
        
    with chart_col2:
        st.subheader("Waste Generation by Month")
        fig_waste = px.bar(df_trends, x="Month", y="Waste (tons)")
        fig_waste.update_traces(marker_color='#60A5FA')
        fig_waste.update_layout(margin=dict(l=0, r=0, t=20, b=0), xaxis_title="Month", yaxis_title="Waste (tons)")
        st.plotly_chart(fig_waste, use_container_width=True)

# -----------------
# DATA ENTRY ADMIN
# -----------------
with tab_admin:
    st.header("Enter Operational Data")
    st.write("Update the factory's current sustainability metrics here. The public dashboard and widget will update instantly.")
    
    with st.form("data_entry_form"):
        e_kwh = st.number_input("Energy Usage (kWh)", min_value=0, value=st.session_state.current_data.get('energy_kwh', 16500000))
        w_m3 = st.number_input("Water Usage (m³)", min_value=0, value=st.session_state.current_data.get('water_m3', 48000))
        waste = st.number_input("Waste Generated (tons)", min_value=0, value=st.session_state.current_data.get('waste_tons', 950))
        recyc = st.number_input("Recycling Rate (%)", min_value=0, max_value=100, value=st.session_state.current_data.get('recycling_rate', 25))
        trans = st.number_input("Transport Emissions (tons CO2)", min_value=0, value=st.session_state.current_data.get('transport_emissions', 1200))
        
        submitted = st.form_submit_button("Publish Data", type="primary")
        if submitted:
            st.session_state.current_data['energy_kwh'] = e_kwh
            st.session_state.current_data['water_m3'] = w_m3
            st.session_state.current_data['waste_tons'] = waste
            st.session_state.current_data['recycling_rate'] = recyc
            st.session_state.current_data['transport_emissions'] = trans
            st.success("Data published successfully! The public dashboard is now updated.")
            st.rerun()
