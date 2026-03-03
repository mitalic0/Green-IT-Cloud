"""
Generate comprehensive dummy data for the Green IT Dashboard.
Creates 6 months of daily emissions data across multiple projects, regions, and services.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

# Define projects, services, and regions
projects = ['proj-app', 'proj-analytics', 'proj-finance', 'proj-hr', 'proj-infra', 'proj-marketing']
services = [
    'compute_engine', 'cloud_storage', 'bigquery', 'vertex_ai', 'cloud_functions',
    'gke', 'pubsub', 'cloud_sql', 'cloud_loadbalancer', 'genai_api'
]
regions = [
    'europe-north1', 'europe-west1', 'us-central1', 'us-east1',
    'asia-south1', 'asia-northeast1', 'australia-southeast1', 'me-central1'
]

# Carbon intensity by region (g CO2 per kWh) - realistic values
carbon_intensity = {
    'europe-north1': 40,      # Very clean (hydropower)
    'europe-west1': 180,      # Medium (mixed)
    'us-central1': 400,       # Moderate (coal heavy)
    'us-east1': 350,          # Moderate
    'asia-south1': 600,       # High (coal heavy)
    'asia-northeast1': 500,   # High
    'australia-southeast1': 650,  # Very high (coal)
    'me-central1': 700        # Very high
}

# Generate data for 6 months (Jan 1 - June 30, 2025)
start_date = datetime(2025, 1, 1)
end_date = datetime(2025, 6, 30)
date_range = pd.date_range(start=start_date, end=end_date, freq='D')

data = []

for date in date_range:
    for project in projects:
        for region in regions:
            # Select 3-5 random services per project/region/day
            selected_services = np.random.choice(services, size=np.random.randint(3, 6), replace=False)
            
            for service in selected_services:
                # Generate usage with some variation and seasonality
                base_usage = np.random.uniform(100, 5000)
                # Add slight weekly pattern (weekends lower)
                weekend_factor = 0.7 if date.weekday() > 4 else 1.0
                usage_amount = base_usage * weekend_factor * np.random.uniform(0.8, 1.2)
                
                # Map service to energy intensity (kWh per usage unit)
                service_energy = {
                    'compute_engine': np.random.uniform(0.01, 0.5),
                    'cloud_storage': np.random.uniform(0.0005, 0.01),
                    'bigquery': np.random.uniform(0.01, 0.2),
                    'vertex_ai': np.random.uniform(0.1, 2.0),
                    'cloud_functions': np.random.uniform(0.0001, 0.01),
                    'gke': np.random.uniform(0.01, 0.5),
                    'pubsub': np.random.uniform(0.00001, 0.0001),
                    'cloud_sql': np.random.uniform(0.001, 0.05),
                    'cloud_loadbalancer': np.random.uniform(0.0001, 0.001),
                    'genai_api': np.random.uniform(0.05, 1.5)
                }
                
                energy_multiplier = service_energy.get(service, 0.01)
                energy_kwh = usage_amount * energy_multiplier
                
                # Get carbon intensity for region
                g_co2_per_kwh = carbon_intensity.get(region, 400)
                
                # Calculate emissions
                emissions_kgco2 = (energy_kwh * g_co2_per_kwh) / 1000  # Convert to kg
                
                # Compute hours (assume 8-hour business day average usage per day)
                compute_hours = usage_amount / 100  # Normalize to compute hours
                
                data.append({
                    'date': date.strftime('%Y-%m-%d'),  # Use ISO format (YYYY-MM-DD)
                    'project_id': project,
                    'service': service,
                    'region': region,
                    'usage_amount': round(usage_amount, 4),
                    'energy_kwh': round(energy_kwh, 4),
                    'g_co2_per_kwh': g_co2_per_kwh,
                    'emissions_kgco2': round(emissions_kgco2, 4),
                    'carbon_emissions_kg': round(emissions_kgco2, 4),
                    'compute_hours': round(compute_hours, 2)
                })

df = pd.DataFrame(data)

# Save to CSV
output_file = 'data/daily_emissions.csv'
df.to_csv(output_file, index=False)
print(f"✅ Generated {len(df)} rows of dummy data → {output_file}")
print(f"   Date range: {start_date.date()} to {end_date.date()}")
print(f"   Projects: {len(projects)}, Services: {len(services)}, Regions: {len(regions)}")
print(f"\n   Sample rows:")
print(df.head(10))
print(f"\n   Summary stats:")
print(df[['usage_amount', 'energy_kwh', 'emissions_kgco2']].describe())
