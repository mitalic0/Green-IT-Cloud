
# Carbon-Aware Cloud Resource Optimization (Green IT)

This project demonstrates a scalable analytics pipeline to analyze
cloud carbon emissions across regions using PySpark and Streamlit.

Dataset: Synthetic Kaggle-based dataset (academic use).
# 🌱 CarbonAware Cloud Optimizer

### A Green IT Analytics Platform for Carbon-Aware Cloud Computing

------------------------------------------------------------------------

## 📌 Overview

CarbonAware Cloud Optimizer is a sustainability-focused cloud analytics
platform that analyzes regional cloud carbon emissions and enables
carbon-aware workload optimization.

The system evaluates carbon intensity across cloud regions and provides
an interactive dashboard to support environmentally responsible
compute-resource allocation decisions.

This project aligns with Green IT principles and sustainable cloud
computing practices.

------------------------------------------------------------------------

## 🎯 Problem Statement

Modern cloud systems typically schedule workloads based on cost and
performance, often ignoring environmental impact.

However, carbon emissions vary significantly across regions depending on
the local energy mix (renewables vs fossil fuels).

This project addresses that gap by:

-   Calculating carbon intensity metrics\
-   Comparing regional sustainability performance\
-   Supporting carbon-aware workload decisions

------------------------------------------------------------------------

## 🧠 Core Logic

Carbon Intensity = Carbon Emissions (kg) ÷ Compute Hours

Lower carbon intensity indicates a more energy-efficient region.

The system:

1.  Ingests cloud usage data\
2.  Cleans and preprocesses the dataset\
3.  Computes carbon intensity\
4.  Aggregates metrics by region\
5.  Displays sustainability insights via an interactive dashboard

------------------------------------------------------------------------

## 🛠️ Tech Stack

-   Programming Language: Python\
-   Big Data Processing: PySpark\
-   Data Analysis: Pandas\
-   Visualization & UI: Streamlit\
-   Containerization: Docker\
-   Version Control: Git & GitHub

------------------------------------------------------------------------

## 🚀 How to Run Locally

1.  Clone the repository\
    git clone
    https://github.com/YOUR_USERNAME/carbonaware-cloud-optimizer.git

2.  Install dependencies\
    pip install -r requirements.txt

3.  Run the application\
    streamlit run dashboard/app.py

------------------------------------------------------------------------

## 🐳 Run with Docker

docker build -t carbonaware-cloud .\
docker run -p 8501:8501 carbonaware-cloud

Then open: http://localhost:8501

------------------------------------------------------------------------

## 📸 Screenshots

![Homepage](screenshots/homepage.png)

![Filtered Data](screenshots/filtered_data.png)

![Key Metrics](screenshots/key_metrics.png)

![Analytics](screenshots/analytics.png)

------------------------------------------------------------------------

## 📚 Dataset

This project uses a synthetic cloud carbon emissions dataset sourced
from Kaggle.

The dataset is used strictly for academic purposes.

------------------------------------------------------------------------

## 🔮 Future Improvements

-   Integration with real-time carbon intensity APIs\
-   Predictive carbon-aware workload scheduling\
-   Integration with cloud orchestration tools\
-   Automated optimization engine

------------------------------------------------------------------------

## 🌍 Sustainability Impact

By identifying carbon-efficient cloud regions, this system demonstrates
how data-driven decision-making can reduce the environmental footprint
of cloud computing while maintaining performance.

------------------------------------------------------------------------

## 👩‍💻 Author

Mitali Chaudhari\
BTech -- Computer Science Engineering\
Interest Areas: Green IT, Cloud Computing, Data Engineering, Sustainable
Systems
