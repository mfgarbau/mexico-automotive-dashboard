# Mexico's Automotive Transformation (2016–2026)

For this individual project, I wanted to understand how vehicle production in Mexico has changed over the last decade. I started by looking at the impact of the pandemic, but as I explored the data, I found another interesting story: light trucks have become a much larger part of Mexico's production.

I used monthly production data from INEGI's *Registro Administrativo de la Industria Automotriz de Vehículos Ligeros* (RAIAVL). I combined the annual CSV files with Python and pandas, cleaned the data, and built an interactive dashboard in Streamlit. I used Matplotlib for the charts and kept the design simple so the results would be easy to read.

## What the dashboard shows

The dashboard has four sections:

1. **The Recovery:** monthly vehicle production from 2016 to 2026, including a 12-month moving average to make the general trend easier to see.
2. **The Manufacturers:** the ten manufacturers with the highest cumulative production during the selected complete years.
3. **An Uneven Recovery:** a comparison of production by manufacturer in 2019 and 2025. This helps show that companies did not all recover in the same way.
4. **The Structural Shift:** how the share of passenger cars and light trucks changed between 2016 and 2025.

There are filters for year, manufacturer, and vehicle type. Not every filter applies to every chart: some comparisons use fixed years so they stay meaningful. The dashboard shows which filters apply in each section.

## Main finding

One result that stood out to me was the change in the types of vehicles being produced. Light trucks went from about **42.5% of production in 2016** to **77.2% in 2025**. This suggests that the industry has not only recovered from disruptions but has also changed its production mix.

## How to run the project

1. Download or clone this repository.
2. Make sure the cleaned dataset is saved at `data/processed/produccion_limpia.csv`.
3. Open a terminal in the project folder and install the required libraries:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the dashboard:

   ```bash
   python -m streamlit run app.py
   ```

Streamlit will show a local address where you can open the dashboard in your browser.

## Project files

- `app.py` — Streamlit dashboard, filters, and charts.
- `clean_data.py` — reads, combines, and prepares the production CSV files.
- `explore_data.py` — initial checks of production totals, manufacturers, and available months (if included in the repository).
- `data/raw/` — original INEGI production CSV files used for cleaning.
- `data/processed/produccion_limpia.csv` — cleaned dataset used by the dashboard.
- `requirements.txt` — Python libraries needed to run the app.

If you want to rebuild the cleaned dataset, place the annual CSV files in `data/raw/` and run `python clean_data.py` before starting Streamlit.

## Data limitations

RAIAVL is based on information reported by manufacturers, so it does not cover every brand. Some figures can also be revised, and changes in company names or reporting groups can affect comparisons across years. The data do not provide vehicle prices or production by individual plant. Also, **2026 only includes January through October**, so I do not compare its partial-year total directly with a full year.

**Data source:** [INEGI — RAIAVL](https://www.inegi.org.mx/investigacion/datosprimarios/raiavl/)
