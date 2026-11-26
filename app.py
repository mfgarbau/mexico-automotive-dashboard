import streamlit as st
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Page configuration
st.set_page_config(
    page_title="Mexico's Automotive Industry",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Shared palette
NAVY = "#17324F"
BLUE = "#2F5DA8"
LIGHT_GREY = "#C9CED6"
GREY = "#B7BEC8"
DARK = "#263238"
RED = "#C45A5A"
MUTED = "#74869A"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Inter", "Segoe UI", "Helvetica", "Arial", "DejaVu Sans"],
    "figure.dpi": 150,
    "savefig.dpi": 150,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.edgecolor": "#DDDDDD",
    "axes.labelcolor": "#52657B",
    "axes.labelsize": 10,
    "xtick.color": "#52657B",
    "ytick.color": "#52657B",
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "legend.fontsize": 10,
})

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* General appearance */
.stApp {background: #FAFBFD; color: #263443;}
.block-container {max-width: 1160px; padding-top: 2rem; padding-bottom: 3rem;}
html, body, [class*="st-"], .stApp {font-family: 'Inter', 'Segoe UI', sans-serif;}
h1, h2, h3 {font-family: 'Inter', 'Segoe UI', sans-serif; color: #17324F; letter-spacing: -.4px;}
p {line-height: 1.65;}

/* Hide Streamlit chrome for a cleaner presentation */
#MainMenu, footer {visibility: hidden;}
header[data-testid="stHeader"] {background: transparent;}

/* Editorial cover */
.dashboard-header {background: #FFFFFF; border-top: 5px solid #244F79;
    border: 1px solid #E2E8F0; border-top: 5px solid #244F79;
    border-radius: 0 0 10px 10px; padding: 30px 34px; margin-bottom: 22px;}
.header-eyebrow {color: #356A9A; font-size: 11px; font-weight: 700;
    letter-spacing: 1.8px; margin-bottom: 12px;}
.header-title {color: #17324F; font-size: 36px; font-weight: 700;
    letter-spacing: -1px; line-height: 1.15; margin-bottom: 13px;}
.header-description {color: #52657B; font-size: 15.5px; line-height: 1.6;
    max-width: 760px; margin-bottom: 16px;}
.header-meta {color: #7A8B9D; font-size: 12px;}

/* Section headers */
.section-header {margin: 8px 0 14px 0;}
.section-number {display: inline-block; color: #FFFFFF; background: #244F79;
    font-size: 11px; font-weight: 700; letter-spacing: 1.2px;
    padding: 3px 9px; border-radius: 4px; margin-bottom: 10px;}
.section-title {color: #17324F; font-size: 26px; font-weight: 700;
    letter-spacing: -.6px; line-height: 1.25; margin-bottom: 6px;}
.section-subtitle {color: #52657B; font-size: 15px; max-width: 780px;}

/* Filter chips: tell the reader which filters affect each chart */
.chip-row {margin: 4px 0 14px 0;}
.chip {display: inline-block; font-size: 11.5px; padding: 3px 10px;
    border-radius: 999px; margin: 0 6px 6px 0; font-weight: 500;}
.chip-on {background: #E6EEF7; color: #244F79; border: 1px solid #C9D9EA;}
.chip-off {background: #F4F5F7; color: #8A96A3; border: 1px dashed #D3D8DE;}

/* Sidebar */
section[data-testid="stSidebar"] {background: #F0F4F8; border-right: 1px solid #E0E7EF;}
section[data-testid="stSidebar"] h2 {color: #17324F;}
.sidebar-summary {background: #FFFFFF; border: 1px solid #E0E7EF; border-radius: 8px;
    padding: 12px 14px; font-size: 12.5px; color: #36516C; line-height: 1.7;}
.sidebar-summary b {color: #17324F;}

/* KPI cards */
[data-testid="stMetric"] {background: #FFFFFF; border: 1px solid #E1E8F0;
    border-radius: 10px; padding: 18px 20px;}
[data-testid="stMetricLabel"] p {color: #74869A; font-size: 12px; font-weight: 600;
    text-transform: uppercase; letter-spacing: .8px;}
[data-testid="stMetricValue"] {color: #244F79; font-weight: 700;}

/* Chart cards */
[data-testid="stVerticalBlockBorderWrapper"] {background: #FFFFFF;
    border-color: #E1E8F0 !important; border-radius: 10px !important;}

/* Insights, captions, dividers */
[data-testid="stAlert"] {background: #F1F6FA; border: 1px solid #DFE8F1;
    border-left: 4px solid #2F5DA8; border-radius: 6px;}
[data-testid="stAlert"] p {color: #36516C;}
[data-testid="stCaptionContainer"] p {color: #74869A; font-size: 12px;}
hr {border-color: #E2E8F0 !important; margin: 2.2rem 0 !important;}

.app-footer {color: #8A96A3; font-size: 12px; text-align: center; margin-top: 30px;}

@media (max-width: 700px) {
    .dashboard-header {padding: 23px 20px;}
    .header-title {font-size: 27px;}
    .section-title {font-size: 22px;}
    .block-container {padding-left: 1rem; padding-right: 1rem;}
}
</style>
""", unsafe_allow_html=True)

# UI HELPERS (presentation only)

def section_header(number, title, subtitle):
    st.markdown(f"""
    <div class="section-header">
        <div class="section-number">{number}</div>
        <div class="section-title">{title}</div>
        <div class="section-subtitle">{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)


def filter_chips(active, inactive):
    """Small badges showing which sidebar filters apply to a chart."""
    chips = "".join(f'<span class="chip chip-on">✓ {f}</span>' for f in active)
    chips += "".join(f'<span class="chip chip-off">{f} not applied</span>' for f in inactive)
    st.markdown(f'<div class="chip-row">{chips}</div>', unsafe_allow_html=True)


def show_chart(fig):
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


# Load dataset
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "processed" / "produccion_limpia.csv"

df = pd.read_csv(DATA_PATH)
df["DATE"] = pd.to_datetime(df["DATE"])


# Filters


st.sidebar.header("Explore the Data")

st.sidebar.write(
    "Customize the analysis using the filters below."
)

# Year range
year_range = st.sidebar.slider(
    "Select year range",
    min_value=2016,
    max_value=2026,
    value=(2016, 2026)
)

# Manufacturer filter
manufacturers = ["All Manufacturers"] + sorted(
    df["MARCA"].dropna().unique().tolist()
)

selected_manufacturer = st.sidebar.selectbox(
    "Manufacturer",
    manufacturers
)

# Vehicle type filter
vehicle_types = ["All Vehicle Types"] + sorted(
    df["TIPO"].dropna().unique().tolist()
)

selected_type = st.sidebar.selectbox(
    "Vehicle Type",
    vehicle_types
)

# Apply filters
df_filtered = df[
    df["ANIO"].between(year_range[0], year_range[1])
].copy()

if selected_manufacturer != "All Manufacturers":
    df_filtered = df_filtered[
        df_filtered["MARCA"] == selected_manufacturer
    ]

if selected_type != "All Vehicle Types":
    df_filtered = df_filtered[
        df_filtered["TIPO"] == selected_type
    ]

st.sidebar.divider()

# Current selection summary
st.sidebar.markdown(f"""
<div class="sidebar-summary">
    <b>Current selection</b><br>
    Years: {year_range[0]}–{year_range[1]}<br>
    Manufacturer: {selected_manufacturer}<br>
    Vehicle type: {selected_type}
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.caption(
    "Source: INEGI RAIAVL | 2016–2026"
)

# Dashboard

st.markdown("""
<div class="dashboard-header">
    <div class="header-eyebrow">AUTOMOTIVE INDUSTRY INTELLIGENCE</div>
    <div class="header-title">Mexico's Automotive Transformation</div>
    <div class="header-description">Exploring a decade of vehicle production, industry recovery, and the structural shift toward light trucks.</div>
    <div class="header-meta">2016–2026 &nbsp; | &nbsp; INEGI RAIAVL &nbsp; | &nbsp; Interactive Industry Analysis</div>
</div>
""", unsafe_allow_html=True)

# KPI row for the current selection 
if not df_filtered.empty:
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Vehicles produced", f"{df_filtered['UNI_VEH'].sum() / 1_000_000:,.2f}M")
    k2.metric(
    "Years covered",
    f"{df_filtered['ANIO'].nunique()} years"
)
    k3.metric("Manufacturers", f"{df_filtered['MARCA'].nunique()}")
    k4.metric("Vehicle types", f"{df_filtered['TIPO'].nunique()}")


# Section 1: The recovery


st.divider()

section_header(
    "01",
    "The Recovery",
    "Understanding Mexico's automotive production "
    "before, during, and after the pandemic."
)

filter_chips(["Years", "Manufacturer", "Vehicle type"], [])

# Monthly production
monthly = (
    df_filtered.groupby("DATE", as_index=False)["UNI_VEH"]
    .sum()
    .sort_values("DATE")
)

# 12-month moving average
monthly["ROLLING_12M"] = (
    monthly["UNI_VEH"]
    .rolling(12, min_periods=12)
    .mean()
)

if monthly.empty:
    st.warning("No production data for this combination of filters. Try widening the selection.")
else:
    with st.container(border=True):
        fig, ax = plt.subplots(figsize=(12, 5))

        # Monthly production line
        ax.plot(
            monthly["DATE"],
            monthly["UNI_VEH"] / 1000,
            color=LIGHT_GREY,
            linewidth=1.5,
            label="Monthly production"
        )

        # Moving average line
        ax.plot(
            monthly["DATE"],
            monthly["ROLLING_12M"] / 1000,
            color=BLUE,
            linewidth=2.8,
            label="12-month moving average"
        )

        # Pandemic annotation
        ax.axvspan(
            pd.Timestamp("2020-03-01"),
            pd.Timestamp("2020-06-01"),
            color="#E9EDF2",
            alpha=0.7
        )

        
        if monthly["DATE"].min() <= pd.Timestamp("2020-06-01") <= monthly["DATE"].max() + pd.DateOffset(months=3):
            ax.text(
                pd.Timestamp("2020-04-15"),
                0.97,
                "COVID-19\nshutdown",
                transform=ax.get_xaxis_transform(),
                ha="center",
                va="top",
                fontsize=9,
                color=MUTED
            )

        ax.set_title(
            "Monthly vehicle production in Mexico",
            fontsize=14,
            fontweight="bold",
            loc="left",
            pad=20,
            color=DARK
        )

        ax.set_ylabel("Vehicles produced (thousands)")

        ax.xaxis.set_major_locator(mdates.YearLocator())
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color("#DDDDDD")
        ax.grid(axis="y", color="#EAEAEA", linewidth=0.7)
        ax.tick_params(axis="both", length=0)

        ax.legend(frameon=False, loc="upper left")

        plt.tight_layout()
        show_chart(fig)

        st.caption(
            "Source: INEGI RAIAVL | "
            f"Monthly light-vehicle production, {year_range[0]}–{year_range[1]}."
        )

st.info(
    "The chart shows monthly production for the selected "
    "period, manufacturer, and vehicle type. "
    "The blue line represents the 12-month moving average."
)


# Section 2: The manufacturers 

st.divider()

section_header(
    "02",
    "The Manufacturers",
    "Which manufacturers have contributed the most "
    "to Mexico's automotive production over the last decade?"
)

filter_chips(["Years (complete years only)", "Vehicle type"], ["Manufacturer"])

df_brands = df[
    df["ANIO"].between(
        max(year_range[0], 2016),
        min(year_range[1], 2025)
    )
].copy()

# Apply vehicle type filter
if selected_type != "All Vehicle Types":
    df_brands = df_brands[
        df_brands["TIPO"] == selected_type
    ]

top_brands = (
    df_brands.groupby("MARCA")["UNI_VEH"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

if top_brands.empty:
    st.warning("No complete years of data in the selected range.")
else:
    with st.container(border=True):
        fig2, ax2 = plt.subplots(figsize=(11, 5.5))

        # Highlight the leader; if a manufacturer is selected in the
        # sidebar, highlight it too so the reader can find it
        colors = [
            BLUE if brand == top_brands.idxmax()
            else NAVY if brand == selected_manufacturer
            else LIGHT_GREY
            for brand in top_brands.index
        ]

        bars = ax2.barh(
            top_brands.index,
            top_brands.values / 1_000_000,
            color=colors,
            height=0.65
        )

        # Direct value labels
        for bar in bars:
            width = bar.get_width()

            ax2.text(
                width + 0.08,
                bar.get_y() + bar.get_height() / 2,
                f"{width:.2f}M",
                va="center",
                fontsize=10,
                color=DARK
            )

        ax2.set_title(
            "Leading Automotive Manufacturers in Mexico",
            fontsize=14,
            fontweight="bold",
            loc="left",
            pad=20,
            color=DARK
        )

        ax2.set_xlabel("Vehicles produced (millions)")
        ax2.set_xlim(0, top_brands.max() / 1_000_000 * 1.18)

        ax2.spines[["top", "right", "left", "bottom"]].set_visible(False)
        ax2.tick_params(axis="both", length=0)
        ax2.grid(False)

        plt.tight_layout()
        show_chart(fig2)

        st.caption(
            "Source: INEGI RAIAVL | "
            "Cumulative light-vehicle production, "
            f"{max(year_range[0], 2016)}–{min(year_range[1], 2025)}."
        )


# Section 3

st.divider()

section_header(
    "03",
    "An Uneven Recovery",
    "Although Mexico's overall vehicle production recovered, "
    "individual manufacturers followed different trajectories."
)

filter_chips([], ["Years (fixed: 2019 vs. 2025)", "Manufacturer", "Vehicle type"])

# Compare 2019 and 2025
comparison = df[df["ANIO"].isin([2019, 2025])].copy()

brand_year = (
    comparison.groupby(["MARCA", "ANIO"])["UNI_VEH"]
    .sum()
    .unstack(fill_value=0)
)

# Include manufacturers producing in both years
brand_year = brand_year[
    (brand_year[2019] > 0) &
    (brand_year[2025] > 0)
].copy()

# Select largest manufacturers in 2025
brand_year = brand_year.nlargest(8, 2025)
brand_year = brand_year.sort_values(2025)

with st.container(border=True):
    fig3, ax3 = plt.subplots(figsize=(12, 7))

    for brand, row in brand_year.iterrows():

        y2019 = row[2019] / 1000
        y2025 = row[2025] / 1000

        color = BLUE if y2025 >= y2019 else RED

        ax3.plot(
            [0, 1],
            [y2019, y2025],
            color=color,
            linewidth=2.5,
            alpha=0.85
        )

        ax3.scatter(
            [0, 1],
            [y2019, y2025],
            color=color,
            s=50,
            zorder=3
        )

        ax3.text(
            -0.04, y2019,
            f"{brand}  {y2019:,.0f}",
            ha="right",
            va="center",
            fontsize=9,
            color=DARK
        )

        change = (row[2025] / row[2019] - 1) * 100

        ax3.text(
            1.04, y2025,
            f"{y2025:,.0f}  ({change:+.1f}%)",
            ha="left",
            va="center",
            fontsize=9,
            color=color,
            fontweight="bold"
        )

    ax3.set_xlim(-0.65, 1.48)
    ax3.set_xticks([0, 1])
    ax3.set_xticklabels(
        ["2019", "2025"],
        fontsize=12,
        fontweight="bold"
    )

    ax3.xaxis.tick_top()

    ax3.set_ylabel("Vehicles produced (thousands)")

    ax3.set_title(
        "Not all manufacturers recovered at the same pace",
        fontsize=14,
        fontweight="bold",
        loc="left",
        pad=45,
        color=DARK
    )

    # Color legend (blue = grew, red = declined)
    ax3.text(
        0, 1.075,
        "●  Above 2019 level",
        transform=ax3.transAxes,
        color=BLUE,
        fontsize=10,
        fontweight="bold"
    )
    ax3.text(
        0.22, 1.075,
        "●  Below 2019 level",
        transform=ax3.transAxes,
        color=RED,
        fontsize=10,
        fontweight="bold"
    )

    ax3.spines[["top", "right", "bottom", "left"]].set_visible(False)
    ax3.tick_params(axis="both", length=0)
    ax3.grid(False)

    plt.tight_layout(rect=[0.08, 0.04, 0.92, 0.94])
    show_chart(fig3)

    st.caption(
        "Source: INEGI RAIAVL | "
        "Annual production comparison, 2019 vs. 2025. "
        "Eight largest manufacturers in 2025."
    )

st.info(
    "Manufacturers experienced different recovery patterns. "
    "Mazda, Ford Motor, and Toyota increased their production "
    "compared with 2019, while Volkswagen and Chrysler "
    "recorded lower production levels."
)


# Section 4: The structural shift 

st.divider()

section_header(
    "04",
    "The Structural Shift",
    "Beyond the recovery in production volumes, Mexico's "
    "automotive industry has experienced a major transformation "
    "in the types of vehicles being manufactured."
)

filter_chips(["Manufacturer"], ["Years (fixed: 2016–2025)", "Vehicle type"])

# Use complete years (2016–2025)
df_types = df[
    df["ANIO"].between(2016, 2025)
].copy()

# Apply manufacturer filter
if selected_manufacturer != "All Manufacturers":
    df_types = df_types[
        df_types["MARCA"] == selected_manufacturer
    ]


# Calculate production by year and vehicle type
type_year = (
    df_types.groupby(["ANIO", "TIPO"])["UNI_VEH"]
    .sum()
    .unstack(fill_value=0)
)

# Ensure both categories always exist
type_year = type_year.reindex(
    index=range(2016, 2026),
    columns=["Automóviles", "Camiones ligeros"],
    fill_value=0
)

# Don't treat years without production as 0% shares
type_year = type_year.loc[type_year.sum(axis=1) > 0]


# Convert production into percentage shares
type_share = type_year.div(
    type_year.sum(axis=1), axis=0
) * 100

years = type_share.index

# Identify available years
available_years = type_share.index.tolist()

if len(available_years) >= 2:
    first_year = available_years[0]
    last_year = available_years[-1]

    first_share = type_share.loc[
        first_year, "Camiones ligeros"
    ]

    last_share = type_share.loc[
        last_year, "Camiones ligeros"
    ]

    difference = last_share - first_share

else:
    first_year = None
    last_year = None
    first_share = None
    last_share = None
    difference = None


if type_share.empty:
    st.warning("The selected manufacturer has no production between 2016 and 2025.")
else:
    with st.container(border=True):
        fig4, ax4 = plt.subplots(figsize=(12, 5.5))

        # Light trucks
        ax4.plot(
            years,
            type_share["Camiones ligeros"],
            color=BLUE,
            linewidth=3,
            marker="o",
            markersize=5
        )

        # Passenger cars
        ax4.plot(
            years,
            type_share["Automóviles"],
            color=GREY,
            linewidth=2.5,
            marker="o",
            markersize=5
        )

        # Direct labels
        for category, color, label in [
            ("Camiones ligeros", BLUE, "Light trucks"),
            ("Automóviles", GREY, "Passenger cars")
        ]:
            last_value = type_share[category].iloc[-1]

            ax4.text(
                years[-1] + 0.25,
                last_value,
                f"{label}  {last_value:.1f}%",
                color=color,
                fontsize=11,
                fontweight="bold",
                va="center"
            )

        # Title 
        ax4.set_title(
            "Light-truck share of vehicle production",
            fontsize=14,
            fontweight="bold",
            loc="left",
            pad=28,
            color=DARK
        )

        ax4.text(
            0, 1.03,
            "Share of annual vehicle production by type, 2016–2025",
            transform=ax4.transAxes,
            fontsize=10,
            color="#666666"
        )

        # Formatting
        ax4.set_xlim(2016, 2027.5)
        ax4.set_ylim(0, 100)
        ax4.set_xticks(years)
        ax4.set_ylabel("Share of total production (%)")

        ax4.spines[["top", "right", "left"]].set_visible(False)
        ax4.spines["bottom"].set_color("#DDDDDD")

        ax4.grid(axis="y", color="#EEEEEE", linewidth=0.7)
        ax4.tick_params(axis="both", length=0)

        plt.tight_layout(rect=[0, 0.04, 1, 0.94])
        show_chart(fig4)

        st.caption(
            "Source: INEGI RAIAVL | "
            "Annual production by vehicle type, 2016–2025."
        )


if difference is not None:
    direction = (
        "increased" if difference > 0
        else "decreased" if difference < 0
        else "remained unchanged"
    )

    scope = (
        "across all manufacturers"
        if selected_manufacturer == "All Manufacturers"
        else f"for {selected_manufacturer}"
    )

    st.info(
        f"Between {first_year} and {last_year}, "
        f"the light-truck production share {direction} "
        f"by {abs(difference):.1f} percentage points "
        f"{scope}."
    )
else:
    st.info(
        "There are not enough years of production "
        "data to calculate a long-term change."
    )



# ==========================================
# SECTION 5: KEY FINDINGS
# ==========================================

st.divider()

section_header(
    "05",
    "Key Findings & Recommendations",
    "What do Mexico's automotive production trends "
    "mean for industry decision-makers?"
)

st.markdown("### Key Findings")

st.markdown("""
**01 / Recovery after disruption**

Mexico's automotive production declined sharply in
2020 and 2021, before recovering to approximately
3.99 million vehicles in 2024.

**02 / Uneven manufacturer recovery**

Not all manufacturers recovered at the same pace.
Some increased production beyond 2019 levels,
while others remained below pre-pandemic output.

**03 / Shift toward light trucks**

Light trucks increased their production share from
approximately 42.5% in 2016 to 77.2% in 2025,
indicating a major transformation in Mexico's
automotive manufacturing mix.
""")

st.markdown("### Recommendations")

st.markdown("""
**For automotive manufacturers**

Monitor changes in vehicle production mix when
evaluating manufacturing capacity and future investments.

**For industry analysts**

Evaluate manufacturer performance individually,
rather than assuming national recovery represents
every company's performance.

**For strategic decision-makers**

Consider long-term production trends and changes
in vehicle type when making investment decisions.
""")

st.caption(
    "Findings refer to the national historical analysis "
    "and do not change with sidebar filters."
)

# Data Limitations

st.divider()

st.subheader("Data Limitations")

st.markdown("""
- **Coverage:** Not all automotive brands report
  production data to INEGI.

- **Preliminary figures:** Recent production data
  may be revised in future publications.

- **Manufacturer classifications:** Changes in
  company names and reporting groups may affect
  comparisons across years.

- **Data scope:** The registry does not include
  vehicle prices, plant-level production, or
  detailed import-origin information.

- **Incomplete year:** The 2026 dataset currently
  contains information through October.
""")


# Footer
st.markdown(
    '<div class="app-footer">Data: INEGI — Registro Administrativo de la Industria '
    'Automotriz de Vehículos Ligeros (RAIAVL)</div>',
    unsafe_allow_html=True
)

