import io
import base64
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


def fig_to_base64(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight")
    buf.seek(0)
    data = base64.b64encode(buf.read()).decode("utf-8")
    plt.close(fig)
    return data


def make_bar(series, title, xlabel=None, ylabel=None, top_n=10):
    s = series.sort_values(ascending=False).head(top_n)
    fig, ax = plt.subplots(figsize=(8, max(3, 0.3 * len(s))))
    s.plot(kind="bar", ax=ax)
    ax.set_title(title)
    if xlabel:
        ax.set_xlabel(xlabel)
    if ylabel:
        ax.set_ylabel(ylabel)
    return fig_to_base64(fig)


def generate_report(data_path: str, out_path: str):
    df = pd.read_csv(data_path, parse_dates=["date"]) 

    total_emissions = df["emissions_kgco2"].sum()
    emissions_by_project = df.groupby("project_id")["emissions_kgco2"].sum()
    emissions_by_service = df.groupby("service")["emissions_kgco2"].sum()
    emissions_by_region = df.groupby("region")["emissions_kgco2"].sum()

    proj_chart = make_bar(emissions_by_project, "Top projects by emissions (kg CO2)")
    svc_chart = make_bar(emissions_by_service, "Top services by emissions (kg CO2)")
    reg_chart = make_bar(emissions_by_region, "Emissions by region (kg CO2)")

    # Small tables as HTML
    top_projects_html = emissions_by_project.sort_values(ascending=False).head(10).to_frame().to_html(classes='table table-striped')
    top_services_html = emissions_by_service.sort_values(ascending=False).head(10).to_frame().to_html(classes='table table-striped')

    html = f"""
    <html>
    <head>
      <meta charset="utf-8" />
      <title>Green IT - Emissions Report</title>
      <style>
        body {{ font-family: Arial, sans-serif; padding: 20px; }}
        .kpi {{ font-size: 1.2em; margin-bottom: 10px; }}
        img {{ max-width: 100%; height: auto; }}
      </style>
    </head>
    <body>
      <h1>Green IT — Emissions Report</h1>
      <p class="kpi"><strong>Total emissions (kg CO2):</strong> {total_emissions:,.2f}</p>

      <h2>Top projects</h2>
      {top_projects_html}
      <img src="data:image/png;base64,{proj_chart}" alt="projects">

      <h2>Top services</h2>
      {top_services_html}
      <img src="data:image/png;base64,{svc_chart}" alt="services">

      <h2>Emissions by region</h2>
      <img src="data:image/png;base64,{reg_chart}" alt="regions">

      <p>Report generated from <code>{data_path}</code></p>
    </body>
    </html>
    """

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"Report written to: {out.resolve()}")


if __name__ == "__main__":
    data_file = Path(__file__).resolve().parents[1] / "data" / "daily_emissions.csv"
    out_file = Path(__file__).resolve().parents[1] / "dashboard" / "report.html"
    generate_report(str(data_file), str(out_file))
