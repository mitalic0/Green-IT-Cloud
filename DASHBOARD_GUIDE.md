# Green IT Cloud Carbon Dashboard — User Guide

## Quick Start

Run the dashboard:
```bash
streamlit run dashboard/app.py
```

Then open `http://localhost:8501` in your browser.

---

## Sidebar Controls

### 1. **Date Range (Top)**
- **Start date**: Select the beginning of your analysis period
- **End date**: Select the end of your analysis period
- The dashboard shows all data within this date range

**Example:**
- Start: `01/15/2025` (Jan 15)
- End: `03/31/2025` (Mar 31)
- → Dashboard shows Q1 2025 emissions data

---

### 2. **Project Filter** (Optional)
Select one or more projects to focus on. Leave blank to see all.

**Example:**
- Select: `proj-analytics`, `proj-infra`
- → Dashboard shows only these 2 projects' data + all regions + all services

---

### 3. **Service Filter** (Optional)  
Pick specific cloud services to analyze. Leave blank to see all.

**Example:**
- Select: `compute_engine`, `vertex_ai`
- → Dashboard shows only these 2 services across all projects

---

### 4. **Region Filter** (Optional)
Choose cloud regions to compare. Leave blank to see all.

**Example:**
- Select: `europe-north1`, `us-central1`
- → Dashboard shows only European (cleanest) vs US-Central (dirtier) regions

---

### 5. **Aggregation Level**
Choose how to group time-series data:
- **Daily**: See emissions for each day
- **Weekly**: Aggregate by week (smooths noise)
- **Monthly**: Aggregate by month (big trends)

**Example:**
- Select: `Monthly`
- → Time series chart shows avg carbon intensity per month

---

### 6. **Metric to Display**
Choose which metric to analyze:
- `emissions_kgco2` (total CO₂ in kg) — **default, best for volume**
- `energy_kwh` (total energy in kilowatt-hours)
- `usage_amount` (compute units used)

---

### 7. **Pagination Controls**
- **Rows per page**: How many rows to show (default 20)
- **Page**: Navigate between pages

**Example:**
- 5,000 filtered rows ÷ 20 rows/page = 250 pages
- Use pagination to browse all rows

---

## Main Dashboard Sections

### **Filtered Data Table**
Shows raw rows matching your selections. Scroll right to see all columns.

**Columns:**
- `date` - When this record occurred
- `project_id` - Which project used resources
- `service` - Cloud service (Compute, BigQuery, etc.)
- `region` - Data center location
- `usage_amount` - How much was used (units depend on service)
- `energy_kwh` - Energy consumed in kilowatt-hours
- `emissions_kgco2` - CO₂ produced in kilograms
- `carbon_intensity` - **Efficiency metric** (kg CO₂ / compute hour)

---

### **Select Cloud Region Dropdown**
Pick a specific region to drill down.

**Example:**
- Overall data shows 5 regions
- Select: `australia-southeast1`
- → Shows only that region's data in metrics & charts below

---

### **Key Metrics Cards**
Two important numbers:

1. **Total Emissions (kg)**
   - Sum of all CO₂ in your time period & filters
   - Example: `12,456 kg` = 12.5 metric tons

2. **Avg Carbon Intensity (kg/hour)**
   - Efficiency: lower = better (less carbon per compute hour)
   - Example: `0.125` = very efficient
   - Example: `2.5` = less efficient

**Why it matters:**
- High total emissions = high volume (not necessarily bad)
- High intensity = inefficient (workload could move to greener regions)

---

### **Avg Carbon Intensity by Region**
Bar chart showing which regions are greenest.

**Example:**
```
europe-north1:    0.08 kg/hr  ← Cleanest (hydropower)
europe-west1:     0.35 kg/hr
us-central1:      0.82 kg/hr
australia-southeast1: 1.68 kg/hr  ← Dirtiest (coal-heavy)
```

**Action:** Shift compute-heavy workloads to europe-north1.

---

### **Carbon Intensity over Time**
Line chart showing efficiency trends.

**Example 1 (Daily aggregation):**
```
Jan 1:  0.5 kg/hr (high usage = more intense)
Jan 2:  0.3 kg/hr (lighter usage)
Jan 3:  0.6 kg/hr (spike)
```

**Example 2 (Monthly aggregation):**
```
Jan:    0.45 kg/hr (Q1 average)
Feb:    0.38 kg/hr (improving!)
Mar:    0.42 kg/hr (slight regression)
```

---

### **Recommendations (Expandable)**
Simulated decision support showing:
- Region name
- Carbon intensity for that region
- "Shift workload" (if above average) or "Efficient region" (if below)

**Example:**
```
asia-south1:      2.1 kg/hr  → Shift workload
australia-southeast1: 1.8 kg/hr  → Shift workload
europe-north1:    0.08 kg/hr  → Efficient region
```

**Interpretation:** Moving asia-south1 workloads to europe-north1 could reduce emissions by ~96%.

---

## Use Case Examples

### **Example 1: Compare Regions**
**Goal:** Find which cloud region is greenest for my workloads.

1. Set date range: Full month (e.g., `02/01/2025` to `02/28/2025`)
2. Leave Project/Service/Region blank (see all)
3. Aggregation: `Monthly`
4. Look at bar chart: "Avg Carbon Intensity by Region"
5. → See which region has lowest carbon intensity

---

### **Example 2: Analyze One Project Over Time**
**Goal:** Track proj-analytics carbon intensity month-by-month.

1. Set date range: Full quarter (e.g., `01/01/2025` to `03/31/2025`)
2. Select Project: `proj-analytics` only
3. Aggregation: `Monthly`
4. Look at line chart: Shows trend for that project
5. → Are we getting more efficient? Less efficient?

---

### **Example 3: Find Inefficient Services**
**Goal:** Identify which cloud services are carbon-heavy.

1. Set wide date range (e.g., full 6 months)
2. Leave Project/Region blank
3. Select Service: One at a time (e.g., `vertex_ai`)
4. Check "Avg Carbon Intensity"
5. Repeat for other services (e.g., `compute_engine`, `bigquery`)
6. → Compare which service has highest intensity

---

### **Example 4: Regional Deep Dive**
**Goal:** Analyze sydney region (australia-southeast1) workload distribution.

1. Date range: Full month
2. Select Region: `australia-southeast1`
3. After filtering, use "Select Cloud Region" dropdown: `australia-southeast1`
4. Look at raw table: Which projects/services run there?
5. Key Metrics show intensity specific to sydney
6. → Decide if workloads should migrate to europe-north1

---

## Data Columns Explained

| Column | Meaning | Example |
|--------|---------|---------|
| `date` | When recorded | `01/15/2025` |
| `project_id` | GCP project | `proj-app` |
| `service` | Cloud service | `compute_engine` |
| `region` | Data center | `europe-north1` |
| `usage_amount` | Compute units | `1500` (depends on service) |
| `energy_kwh` | Energy used | `450` kWh |
| `g_co2_per_kwh` | Carbon per energy | `40` g/kWh (regional) |
| `emissions_kgco2` | Total CO₂ | `0.018` kg = 18g |
| `carbon_intensity` | Efficiency | `0.012` kg/hour |

---

## Key Insights for German Universities

### **Why Carbon Intensity Matters**
- **Old approach:** "We used 100 kWh, emitted 40 kg CO₂"
  - Doesn't tell you if you're efficient
  
- **New approach:** "We used 100 kWh per 10 compute-hours = 0.01 kg CO₂/hr"
  - Shows actual efficiency
  - Lets you benchmark across regions
  - Guides carbon-aware scheduling

### **Benchmarking**
```
Best (europe-north1):  0.04 kg/hr   ← Hydropower
Good (EU average):     0.45 kg/hr
Bad (coal regions):    1.5+ kg/hr   ← Avoid if possible
```

### **Decision Support**
Use the "Recommendations" section to:
1. Identify above-average intensity services
2. Migrate workloads to green regions
3. Shift batch jobs to off-peak hours
4. Schedule ML training in cleaner regions

---

## Downloading Data

At the bottom, click **"Download filtered CSV"** to export:
- All data matching your filters
- Includes all columns (date, project, service, region, emissions, carbon_intensity, etc.)
- Load into Excel/R/Python for custom analysis

---

## Tips & Tricks

✅ **Do:**
- Start with wide date range, then narrow down
- Use filters to isolate one variable at a time
- Compare regions using the region dropdown
- Check monthly trends to spot patterns

❌ **Don't:**
- Select too many filters at once (data becomes sparse)
- Interpret single-day spikes as trends (use weekly/monthly aggregation)
- Compare dates without adjusting for seasonality

---

## Questions?

For data issues or questions, check:
- [data/daily_emissions.csv](data/daily_emissions.csv) - Raw emissions data
- [data/projects.csv](data/projects.csv) - Project metadata
- [data/services.csv](data/services.csv) - Service descriptions
- [data/regions.csv](data/regions.csv) - Region carbon intensities
