def calculate_transparency_score(data_inputs):
    """
    Calculates a Transparency Score (0-100) based on data completeness.
    """
    total_fields = 8
    provided_fields = 0
    
    if data_inputs.get('production_tons', 0) > 0: provided_fields += 1
    if data_inputs.get('energy_kwh', 0) > 0: provided_fields += 1
    if data_inputs.get('water_m3', 0) > 0: provided_fields += 1
    if data_inputs.get('waste_tons', 0) > 0: provided_fields += 1
    if data_inputs.get('recycling_rate', 0) > 0: provided_fields += 1
    if data_inputs.get('transport_emissions', 0) > 0: provided_fields += 1
    if data_inputs.get('aqi', 0) > 0: provided_fields += 1
    if data_inputs.get('pm25', 0) > 0: provided_fields += 1

    base_score = (provided_fields / total_fields) * 100
    
    if data_inputs.get('recycling_rate', 0) > 10:
        base_score = min(100, base_score + 5)
        
    return int(base_score)

def calculate_carbon_footprint(data_inputs):
    energy_emissions = data_inputs.get('energy_kwh', 0) * 0.4
    waste_emissions = data_inputs.get('waste_tons', 0) * 50
    transport_emissions = data_inputs.get('transport_emissions', 0)
    
    total = energy_emissions + waste_emissions + transport_emissions
    return total / 1000

def get_air_quality_status(aqi):
    if aqi <= 50:
        return "Good 🟢", "Air quality is satisfactory, and air pollution poses little or no risk."
    elif aqi <= 100:
        return "Moderate 🟡", "Air quality is acceptable. However, there may be a risk for some people."
    elif aqi <= 150:
        return "Unhealthy for Sensitive Groups 🟠", "Members of sensitive groups may experience health effects."
    else:
        return "Unhealthy 🔴", "Some members of the general public may experience health effects."

def get_environmental_impact(co2_tons):
    """Translate abstract numbers into real-world impact."""
    # A typical passenger vehicle emits about 4.6 metric tons of CO2 per year
    cars_equivalent = int(co2_tons / 4.6)
    # A mature tree absorbs about 22kg (0.022 tons) of CO2 per year
    trees_needed = int(co2_tons / 0.022)
    return {
        "cars": cars_equivalent,
        "trees": trees_needed
    }
