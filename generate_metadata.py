"""
Generate companion metadata CSVs for the Green IT Dashboard.
"""

import pandas as pd

# Projects metadata
projects_data = [
    {'project_id': 'proj-app', 'project_name': 'Web Application', 'team': 'Product'},
    {'project_id': 'proj-analytics', 'project_name': 'Analytics Platform', 'team': 'Data Science'},
    {'project_id': 'proj-finance', 'project_name': 'Financial Systems', 'team': 'Finance'},
    {'project_id': 'proj-hr', 'project_name': 'HR Portal', 'team': 'HR'},
    {'project_id': 'proj-infra', 'project_name': 'Infrastructure', 'team': 'DevOps'},
    {'project_id': 'proj-marketing', 'project_name': 'Marketing Platform', 'team': 'Marketing'},
]
pd.DataFrame(projects_data).to_csv('data/projects.csv', index=False)
print("✅ Created data/projects.csv")

# Services metadata
services_data = [
    {'service': 'compute_engine', 'service_name': 'Compute Engine', 'service_type': 'Compute'},
    {'service': 'cloud_storage', 'service_name': 'Cloud Storage', 'service_type': 'Storage'},
    {'service': 'bigquery', 'service_name': 'BigQuery', 'service_type': 'Analytics'},
    {'service': 'vertex_ai', 'service_name': 'Vertex AI', 'service_type': 'ML'},
    {'service': 'cloud_functions', 'service_name': 'Cloud Functions', 'service_type': 'Serverless'},
    {'service': 'gke', 'service_name': 'Google Kubernetes Engine', 'service_type': 'Compute'},
    {'service': 'pubsub', 'service_name': 'Pub/Sub', 'service_type': 'Messaging'},
    {'service': 'cloud_sql', 'service_name': 'Cloud SQL', 'service_type': 'Database'},
    {'service': 'cloud_loadbalancer', 'service_name': 'Load Balancer', 'service_type': 'Networking'},
    {'service': 'genai_api', 'service_name': 'Generative AI API', 'service_type': 'ML'},
]
pd.DataFrame(services_data).to_csv('data/services.csv', index=False)
print("✅ Created data/services.csv")

# Regions metadata
regions_data = [
    {'region': 'europe-north1', 'region_name': 'Finland', 'continent': 'Europe', 'carbon_intensity_gco2_kwh': 40},
    {'region': 'europe-west1', 'region_name': 'Belgium', 'continent': 'Europe', 'carbon_intensity_gco2_kwh': 180},
    {'region': 'us-central1', 'region_name': 'Iowa, USA', 'continent': 'North America', 'carbon_intensity_gco2_kwh': 400},
    {'region': 'us-east1', 'region_name': 'South Carolina, USA', 'continent': 'North America', 'carbon_intensity_gco2_kwh': 350},
    {'region': 'asia-south1', 'region_name': 'Delhi, India', 'continent': 'Asia', 'carbon_intensity_gco2_kwh': 600},
    {'region': 'asia-northeast1', 'region_name': 'Tokyo, Japan', 'continent': 'Asia', 'carbon_intensity_gco2_kwh': 500},
    {'region': 'australia-southeast1', 'region_name': 'Sydney, Australia', 'continent': 'Oceania', 'carbon_intensity_gco2_kwh': 650},
    {'region': 'me-central1', 'region_name': 'Doha, Qatar', 'continent': 'Middle East', 'carbon_intensity_gco2_kwh': 700},
]
pd.DataFrame(regions_data).to_csv('data/regions.csv', index=False)
print("✅ Created data/regions.csv")

# Service energy coefficients (kWh per usage unit)
energy_coeff = [
    {'service': 'compute_engine', 'energy_coefficient': 0.25},
    {'service': 'cloud_storage', 'energy_coefficient': 0.005},
    {'service': 'bigquery', 'energy_coefficient': 0.1},
    {'service': 'vertex_ai', 'energy_coefficient': 0.5},
    {'service': 'cloud_functions', 'energy_coefficient': 0.005},
    {'service': 'gke', 'energy_coefficient': 0.25},
    {'service': 'pubsub', 'energy_coefficient': 0.00005},
    {'service': 'cloud_sql', 'energy_coefficient': 0.025},
    {'service': 'cloud_loadbalancer', 'energy_coefficient': 0.0005},
    {'service': 'genai_api', 'energy_coefficient': 0.75},
]
pd.DataFrame(energy_coeff).to_csv('data/service_energy_coefficients.csv', index=False)
print("✅ Created data/service_energy_coefficients.csv")

# Emission factors (already in the script, but keep for reference)
emission_factors = [
    {'region': 'europe-north1', 'g_co2_per_kwh': 40},
    {'region': 'europe-west1', 'g_co2_per_kwh': 180},
    {'region': 'us-central1', 'g_co2_per_kwh': 400},
    {'region': 'us-east1', 'g_co2_per_kwh': 350},
    {'region': 'asia-south1', 'g_co2_per_kwh': 600},
    {'region': 'asia-northeast1', 'g_co2_per_kwh': 500},
    {'region': 'australia-southeast1', 'g_co2_per_kwh': 650},
    {'region': 'me-central1', 'g_co2_per_kwh': 700},
]
pd.DataFrame(emission_factors).to_csv('data/emission_factors.csv', index=False)
print("✅ Created data/emission_factors.csv")

print("\n✅ All metadata CSVs created successfully!")
