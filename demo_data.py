import pandas as pd
import numpy as np

def get_demo_trend_data():
    """
    Generates dummy historical data for Qafqaz Cement (last 12 months)
    """
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    np.random.seed(42)
    
    data = {
        'Month': months,
        'Production (tons)': np.random.randint(100000, 120000, size=12),
        'Energy (MWh)': np.random.randint(15000, 18000, size=12),
        'Water (m3)': np.random.randint(45000, 52000, size=12),
        'Waste (tons)': np.random.randint(800, 1200, size=12),
        'CO2 Emissions (tons)': np.random.randint(22000, 26000, size=12),
        'Recycling Rate (%)': np.random.randint(15, 30, size=12),
        'AQI (Avg)': np.random.randint(40, 75, size=12)
    }
    
    return pd.DataFrame(data)

def get_initial_current_data():
    return {
        'production_tons': 105000,
        'energy_kwh': 16500000,
        'water_m3': 48000,
        'waste_tons': 950,
        'recycling_rate': 25,
        'transport_emissions': 1500,
        'aqi': 55,
        'pm25': 14.2,
        'pm10': 35.1
    }
