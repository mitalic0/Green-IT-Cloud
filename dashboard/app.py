
import streamlit as st
import pandas as pd

st.set_page_config(page_title="CarbonAware Cloud Optimizer", layout="wide")

@st.cache_data(ttl=0)  # No caching to force fresh load
def load_data(path="data/daily_emissions.csv"):
	df = pd.read_csv(path, parse_dates=["date"]) 
	print(f"✅ Loaded {len(df)} rows, date range: {df['date'].min()} to {df['date'].max()}")
	return df

df = load_data()

# Derive carbon_intensity when possible. Use sensible fallbacks to avoid runtime errors
# Prefer explicit columns `carbon_emissions_kg` and `compute_hours` but fall back
# to `emissions_kgco2` and `usage_amount` if those exist.
if "carbon_emissions_kg" not in df.columns and "emissions_kgco2" in df.columns:
	df["carbon_emissions_kg"] = df["emissions_kgco2"]

if "compute_hours" not in df.columns and "usage_amount" in df.columns:
	df["compute_hours"] = df["usage_amount"]

if "carbon_emissions_kg" in df.columns and "compute_hours" in df.columns:
	# avoid division by zero
	df["carbon_intensity"] = df.apply(lambda r: (r["carbon_emissions_kg"]/r["compute_hours"]) if r["compute_hours"] not in (0, None) else float("nan"), axis=1)
else:
	# create column with NaNs so later code can safely reference it
	df["carbon_intensity"] = float("nan")

# Theming: Light green and sustainable colors
st.markdown(
	"""
	<style>
		/* Main app background - light cream/green */
		.stApp { background: #f0f7f0; color: #1b5e20; }
		/* Sidebar - forest green */
		[data-testid="stSidebar"] { background-color: #1b5e20 !important; }
		[data-testid="stSidebar"] * { color: #f0f7f0 !important; }
		/* Header styling */
		.header-banner { background: linear-gradient(135deg, #2e7d32 0%, #1b5e20 100%); padding: 24px; border-radius: 12px; margin-bottom: 20px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }
		.header-banner h1 { margin: 0; color: #f0f7f0; font-size: 32px; }
		.header-banner p { margin: 8px 0 0 0; color: #c8e6c9; font-size: 16px; }
		/* KPI cards */
		.metric-card { background: #ffffff; border-left: 4px solid #2e7d32; padding: 16px; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }
		.metric-value { font-size: 28px; color: #1b5e20; font-weight: 700; }
		.metric-label { color: #1b5e20; font-size: 14px; margin-top: 4px; }
		/* Dataframe styling */
		.stDataFrame { background: white; color: #1b5e20; }
		/* Subheaders */
		.stMarkdown h2 { color: #1b5e20; }
		/* Download button */
		.stDownloadButton button { background-color: #2e7d32 !important; color: white !important; }
		.stDownloadButton button:hover { background-color: #1b5e20 !important; }
	</style>
	""",
	unsafe_allow_html=True,
)

# Banner header
st.markdown(
	"""
	<div class="header-banner">
		<h1>🌿 Green IT — Cloud Carbon Dashboard</h1>
		<p>Interactive sustainability metrics · Track CO₂ emissions and energy use</p>
	</div>
	""",
	unsafe_allow_html=True,
)

st.title = None  # Remove default title since we have a banner

# Sidebar filters
st.sidebar.header("Filters")
projects = sorted(df["project_id"].dropna().unique())
services = sorted(df["service"].dropna().unique())
regions = sorted(df["region"].dropna().unique())

selected_projects = st.sidebar.multiselect("Project", projects, default=[])
selected_services = st.sidebar.multiselect("Service", services, default=[])
selected_regions = st.sidebar.multiselect("Region", regions, default=[])

min_date = df["date"].min().date()
max_date = df["date"].max().date()
st.sidebar.markdown("**Date Range**")
st.sidebar.caption(f"Available: {min_date} → {max_date}")
start_date = st.sidebar.date_input("Start", value=min_date)
end_date = st.sidebar.date_input("End", value=max_date)

# Apply filters
mask = pd.Series(True, index=df.index)
if selected_projects:
	mask &= df["project_id"].isin(selected_projects)
if selected_services:
	mask &= df["service"].isin(selected_services)
if selected_regions:
	mask &= df["region"].isin(selected_regions)
# Always apply date filter
mask &= (df["date"].dt.date >= start_date) & (df["date"].dt.date <= end_date)
filtered = df.loc[mask].copy()

# Allow display if date range is valid (regardless of project/service/region selection)
has_data = len(filtered) > 0

# Determine whether any primary filter is selected (project/service/region)
filters_active = bool(selected_projects or selected_services or selected_regions)

# UI: metric selector and aggregation
available_metrics = [c for c in ["emissions_kgco2", "energy_kwh", "usage_amount", "cost_usd"] if c in df.columns]
metric = st.sidebar.selectbox("Metric", available_metrics, index=0 if "emissions_kgco2" in available_metrics else 0)
agg = st.sidebar.radio("Aggregation", ["Daily", "Weekly", "Monthly"], index=0)

# create period column for aggregation (will be used only if filters are active)
if not filtered.empty:
	if agg == "Daily":
		filtered["period"] = filtered["date"].dt.date
	elif agg == "Weekly":
		filtered["period"] = filtered["date"].dt.to_period("W").apply(lambda r: r.start_time.date())
	else:
		filtered["period"] = filtered["date"].dt.to_period("M").apply(lambda r: r.start_time.date())

# Show welcome message if no filters selected; otherwise show data/charts
if not filters_active:
	st.markdown("## Welcome")
	st.info("Select at least one Project, Service, or Region in the sidebar to display data and charts.")
elif not has_data:
	st.markdown("## Welcome")
	st.info("No data available for the selected date range and filters. Try widening your selection.")
else:
	st.subheader("Filtered data")
	if filtered.empty:
		st.info("No rows match the filters. Try widening your selection.")
	else:
		# Pagination controls
		page_size = st.sidebar.number_input("Rows per page", min_value=5, max_value=200, value=20, step=5)
		total_rows = len(filtered)
		total_pages = (total_rows + page_size - 1) // page_size
		page = st.sidebar.number_input("Page", min_value=1, max_value=max(1, total_pages), value=1)
		start = (page - 1) * page_size
		end = start + page_size
		st.write(f"Showing rows {start+1}–{min(end, total_rows)} of {total_rows}")
		st.dataframe(filtered.iloc[start:end], hide_index=True)

		# Region interactive selector (single-select) and region-level dataframe
		region_choice = st.selectbox("Select Cloud Region", ["All"] + regions)
		if region_choice != "All":
			filtered_region = filtered[filtered["region"] == region_choice]
			st.markdown(f"**Rows for region:** {region_choice}")
			st.dataframe(filtered_region, hide_index=True)
		# Use active_df to reflect region selection in metrics and charts
		active_df = filtered if region_choice == "All" else filtered_region

	# Key metrics (two-column professional layout)
	st.subheader("Key metrics")
	if filtered.empty:
		st.write("No metrics to display.")
	else:
		# Sum the appropriate emissions column on the active dataframe
		if not active_df.empty:
			if "carbon_emissions_kg" in active_df.columns:
				total_emissions = int(active_df["carbon_emissions_kg"].sum())
			elif "emissions_kgco2" in active_df.columns:
				total_emissions = int(active_df["emissions_kgco2"].sum())
			else:
				total_emissions = 0
			avg_carbon_intensity = active_df["carbon_intensity"].mean()
		else:
			total_emissions = 0
			avg_carbon_intensity = float("nan")
		# Handle NaN cases for safe display
		total_emissions_display = f"{total_emissions:,}" if pd.notna(total_emissions) and total_emissions > 0 else "0"
		avg_ci_display = round(avg_carbon_intensity, 3) if pd.notna(avg_carbon_intensity) else 0.0
		
		col1, col2 = st.columns(2)
		# Use custom HTML metric cards so label/value colors match the theme
		col1.markdown(
			f"<div class='metric-card'><div class='metric-value'>{total_emissions_display}</div><div class='metric-label'>Total Emissions (kg)</div></div>",
			unsafe_allow_html=True,
		)
		col2.markdown(
			f"<div class='metric-card'><div class='metric-value'>{avg_ci_display}</div><div class='metric-label'>Avg Carbon Intensity (kg/hour)</div></div>",
			unsafe_allow_html=True,
		)

	# Charts — Carbon intensity by region (clearer context)
	st.subheader("Avg Carbon Intensity by Region")
	if active_df.empty or active_df["carbon_intensity"].dropna().empty:
		st.write("No carbon intensity data to plot.")
	else:
		region_ci = active_df.groupby("region")["carbon_intensity"].mean().sort_values(ascending=False)
		st.bar_chart(region_ci)

	# Time series (prefer carbon_intensity if available)
	st.subheader(f"{ 'carbon_intensity' if 'carbon_intensity' in df.columns else metric } over Time ({agg})")
	if active_df.empty:
		st.write("No data to plot.")
	else:
		series_metric = "carbon_intensity" if active_df["carbon_intensity"].dropna().any() else metric
		time_series = active_df.groupby("period")[series_metric].mean().sort_index()
		time_series.index = pd.to_datetime(time_series.index)
		st.line_chart(time_series)

	# Explanation text
	st.markdown("""
	**Insight:**  
	Cloud regions differ significantly in carbon intensity due to energy mix
	and infrastructure efficiency. Carbon-aware workload allocation can
	reduce emissions without reducing performance.
	""")

	# Optional recommendations (simulated)
	if "carbon_intensity" in df.columns and active_df["carbon_intensity"].dropna().any():
		with st.expander("Recommendations (simulated)"):
			df_reco = active_df[["region", "carbon_intensity"]].dropna().copy()
			df_reco["recommendation"] = df_reco["carbon_intensity"].apply(lambda x: "Shift workload" if x > df_reco["carbon_intensity"].mean() else "Efficient region")
			st.dataframe(df_reco.sort_values("carbon_intensity", ascending=False), hide_index=True)

	# Download filtered data
	csv = active_df.to_csv(index=False)
	st.download_button("Download filtered CSV", data=csv, file_name="filtered_emissions.csv", mime="text/csv")

# Link to static report (generated by scripts/generate_report.py)
#st.sidebar.markdown("---")
#st.sidebar.markdown("[Open static HTML report](dashboard/report.html)")
