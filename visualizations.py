
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "data" / "processed" / "produccion_limpia.csv"

df = pd.read_csv(file_path)
df["DATE"] = pd.to_datetime(df["DATE"])

# Calculate total monthly production
monthly = (
    df.groupby("DATE", as_index=False)["UNI_VEH"]
    .sum()
    .sort_values("DATE")
)

# Calculate 12-month rolling average
monthly["ROLLING_12M"] = (
    monthly["UNI_VEH"]
    .rolling(window=12, min_periods=12)
    .mean()
)

# Create figure
fig, ax = plt.subplots(figsize=(13, 5.5))

BLUE = "#2F5DA8"
LIGHT_GREY = "#C9CED6"
DARK = "#263238"

# Monthly production
ax.plot(
    monthly["DATE"],
    monthly["UNI_VEH"] / 1000,
    color=LIGHT_GREY,
    linewidth=1.5,
    label="Monthly production"
)

# Rolling average
ax.plot(
    monthly["DATE"],
    monthly["ROLLING_12M"] / 1000,
    color=BLUE,
    linewidth=2.8,
    label="12-month moving average"
)

# Highlight pandemic period
ax.axvspan(
    pd.Timestamp("2020-03-01"),
    pd.Timestamp("2020-06-01"),
    color="#E9EDF2",
    alpha=0.7
)

ax.text(
    pd.Timestamp("2020-04-15"),
    ax.get_ylim()[1] * 0.88,
    "COVID-19\nproduction shock",
    ha="center",
    fontsize=9,
    color=DARK
)

# Formatting
ax.set_title(
    "Mexico's automotive production recovered after the 2020 shock",
    fontsize=16,
    fontweight="bold",
    loc="left",
    pad=20,
    color=DARK
)

ax.set_ylabel("Vehicles produced (thousands)", fontsize=10)

ax.xaxis.set_major_locator(mdates.YearLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_visible(False)

ax.grid(axis="y", color="#EAEAEA", linewidth=0.7)
ax.tick_params(axis="both", length=0, labelsize=9)

ax.legend(frameon=False, loc="upper left")

fig.text(
    0.10, 0.01,
    "Source: INEGI RAIAVL | Monthly light-vehicle production, 2016–2026",
    fontsize=9,
    color="#666666"
)

plt.tight_layout(rect=[0, 0.04, 1, 1])
plt.show()


# ==========================================
# GRAPH 2: TOP 10 AUTOMOTIVE MANUFACTURERS



df_brands = df[df["DATE"].dt.year <= 2025].copy()

# Calculate total production by manufacturer
top_brands = (
    df_brands.groupby("MARCA")["UNI_VEH"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values(ascending=True)
)

# Colors
BLUE = "#2F5DA8"
GREY = "#C9CED6"
DARK = "#263238"

# Highlight the leading manufacturer
colors = [
    BLUE if brand == top_brands.idxmax() else GREY
    for brand in top_brands.index
]

# Create figure
fig, ax = plt.subplots(figsize=(11, 6))

bars = ax.barh(
    top_brands.index,
    top_brands.values / 1_000_000,
    color=colors,
    height=0.65
)

# Add value labels
for bar in bars:
    width = bar.get_width()

    ax.text(
        width + 0.08,
        bar.get_y() + bar.get_height() / 2,
        f"{width:.2f}M",
        va="center",
        fontsize=10,
        color=DARK
    )

# Title
ax.set_title(
    "General Motors leads Mexico's vehicle production",
    fontsize=16,
    fontweight="bold",
    loc="left",
    pad=22,
    color=DARK
)

# Subtitle
ax.text(
    0, 1.02,
    "Cumulative light-vehicle production by manufacturer, 2016–2025",
    transform=ax.transAxes,
    fontsize=10,
    color="#666666"
)

# Clean formatting
ax.set_xlabel("Vehicles produced (millions)", fontsize=10)
ax.set_xlim(0, top_brands.max() / 1_000_000 * 1.18)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_visible(False)
ax.spines["bottom"].set_visible(False)

ax.tick_params(axis="y", length=0, labelsize=10)
ax.tick_params(axis="x", length=0, labelsize=9)

ax.grid(False)

# Source
fig.text(
    0.12, 0.02,
    "Source: INEGI RAIAVL | Light-vehicle production, 2016–2025",
    fontsize=9,
    color="#666666"
)

plt.tight_layout(rect=[0, 0.05, 1, 0.95])
plt.show()



# ==========================================
# GRAPH 3: PRODUCTION RECOVERY BY MANUFACTURER
# ==========================================

# Compare pre-pandemic and recent production
comparison = df[df["ANIO"].isin([2019, 2025])].copy()

# Aggregate annual production by manufacturer
brand_year = (
    comparison.groupby(["MARCA", "ANIO"])["UNI_VEH"]
    .sum()
    .unstack(fill_value=0)
)

# Keep manufacturers with production in both years
brand_year = brand_year[
    (brand_year[2019] > 0) &
    (brand_year[2025] > 0)
].copy()

# Select 8 largest manufacturers by 2025 production
brand_year = brand_year.nlargest(8, 2025)

# Sort by 2025 production
brand_year = brand_year.sort_values(2025)

# Colors
BLUE = "#2F5DA8"
RED = "#C45A5A"
DARK = "#263238"

fig, ax = plt.subplots(figsize=(12, 7))

for brand, row in brand_year.iterrows():

    y2019 = row[2019] / 1000
    y2025 = row[2025] / 1000

    color = BLUE if y2025 >= y2019 else RED

    # Connecting line
    ax.plot(
        [0, 1],
        [y2019, y2025],
        color=color,
        linewidth=2.5,
        alpha=0.85
    )

    # Endpoints
    ax.scatter(
        [0, 1],
        [y2019, y2025],
        color=color,
        s=55,
        zorder=3
    )

    # Manufacturer labels
    ax.text(
        -0.04, y2019,
        f"{brand}  {y2019:,.0f}",
        ha="right",
        va="center",
        fontsize=9,
        color=DARK
    )

    # Percentage change
    change = (row[2025] / row[2019] - 1) * 100

    ax.text(
        1.04, y2025,
        f"{y2025:,.0f}  ({change:+.1f}%)",
        ha="left",
        va="center",
        fontsize=9,
        color=color,
        fontweight="bold"
    )

# Formatting
ax.set_xlim(-0.65, 1.48)
ax.set_xticks([0, 1])
ax.set_xticklabels(["2019", "2025"], fontsize=12, fontweight="bold")

ax.xaxis.tick_top()
ax.set_ylabel("Vehicles produced (thousands)", fontsize=10)

ax.set_title(
    "Not all manufacturers recovered at the same pace",
    loc="left",
    fontsize=16,
    fontweight="bold",
    pad=48,
    color=DARK
)

ax.spines[["top", "right", "bottom", "left"]].set_visible(False)
ax.tick_params(axis="both", length=0)
ax.grid(False)

fig.text(
    0.10, 0.02,
    "Source: INEGI RAIAVL | Comparison of annual production, 2019 vs. 2025",
    fontsize=9,
    color="#666666"
)

plt.tight_layout(rect=[0.08, 0.05, 0.92, 0.94])
plt.show()


# ==========================================
# GRAPH 3: PRODUCTION RECOVERY BY MANUFACTURER

# Compare pre-pandemic and recent production
comparison = df[df["ANIO"].isin([2019, 2025])].copy()

# Aggregate annual production by manufacturer
brand_year = (
    comparison.groupby(["MARCA", "ANIO"])["UNI_VEH"]
    .sum()
    .unstack(fill_value=0)
)

# Keep manufacturers with production in both years
brand_year = brand_year[
    (brand_year[2019] > 0) &
    (brand_year[2025] > 0)
].copy()

# Select 8 largest manufacturers by 2025 production
brand_year = brand_year.nlargest(8, 2025)

# Sort by 2025 production
brand_year = brand_year.sort_values(2025)

# Colors
BLUE = "#2F5DA8"
RED = "#C45A5A"
DARK = "#263238"

fig, ax = plt.subplots(figsize=(12, 7))

for brand, row in brand_year.iterrows():

    y2019 = row[2019] / 1000
    y2025 = row[2025] / 1000

    color = BLUE if y2025 >= y2019 else RED

    # Connecting line
    ax.plot(
        [0, 1],
        [y2019, y2025],
        color=color,
        linewidth=2.5,
        alpha=0.85
    )

    # Endpoints
    ax.scatter(
        [0, 1],
        [y2019, y2025],
        color=color,
        s=55,
        zorder=3
    )

    # Manufacturer labels
    ax.text(
        -0.04, y2019,
        f"{brand}  {y2019:,.0f}",
        ha="right",
        va="center",
        fontsize=9,
        color=DARK
    )

    # Percentage change
    change = (row[2025] / row[2019] - 1) * 100

    ax.text(
        1.04, y2025,
        f"{y2025:,.0f}  ({change:+.1f}%)",
        ha="left",
        va="center",
        fontsize=9,
        color=color,
        fontweight="bold"
    )

# Formatting
ax.set_xlim(-0.65, 1.48)
ax.set_xticks([0, 1])
ax.set_xticklabels(["2019", "2025"], fontsize=12, fontweight="bold")

ax.xaxis.tick_top()
ax.set_ylabel("Vehicles produced (thousands)", fontsize=10)

ax.set_title(
    "Not all manufacturers recovered at the same pace",
    loc="left",
    fontsize=16,
    fontweight="bold",
    pad=48,
    color=DARK
)

ax.spines[["top", "right", "bottom", "left"]].set_visible(False)
ax.tick_params(axis="both", length=0)
ax.grid(False)

fig.text(
    0.10, 0.02,
    "Source: INEGI RAIAVL | Comparison of annual production, 2019 vs. 2025",
    fontsize=9,
    color="#666666"
)

plt.tight_layout(rect=[0.08, 0.05, 0.92, 0.94])
plt.show()


# ==========================================
# GRAPH 4: CARS VS. LIGHT TRUCKS


# Use complete years for fair comparisons
df_types = df[df["ANIO"].between(2016, 2025)].copy()

# Calculate annual production by vehicle type
type_year = (
    df_types.groupby(["ANIO", "TIPO"])["UNI_VEH"]
    .sum()
    .unstack(fill_value=0)
)

# Convert production to percentage of annual total
type_share = type_year.div(
    type_year.sum(axis=1), axis=0
) * 100

# Colors
BLUE = "#2F5DA8"
GREY = "#B7BEC8"
DARK = "#263238"

fig, ax = plt.subplots(figsize=(12, 5.5))

years = type_share.index

# Light trucks
ax.plot(
    years,
    type_share["Camiones ligeros"],
    color=BLUE,
    linewidth=3,
    marker="o",
    markersize=5
)

# Passenger cars
ax.plot(
    years,
    type_share["Automóviles"],
    color=GREY,
    linewidth=2.5,
    marker="o",
    markersize=5
)

# Direct labels at the end of each line
for category, color, label in [
    ("Camiones ligeros", BLUE, "Light trucks"),
    ("Automóviles", GREY, "Passenger cars")
]:
    last_value = type_share[category].iloc[-1]

    ax.text(
        2025.25,
        last_value,
        f"{label}  {last_value:.1f}%",
        color=color,
        fontsize=11,
        fontweight="bold",
        va="center"
    )

# Chart title
ax.set_title(
    "Light trucks account for a growing share of Mexico's production",
    fontsize=16,
    fontweight="bold",
    loc="left",
    pad=20,
    color=DARK
)

# Subtitle
ax.text(
    0, 1.02,
    "Share of annual light-vehicle production by type, 2016–2025",
    transform=ax.transAxes,
    fontsize=10,
    color="#666666"
)

# Formatting
ax.set_xlim(2016, 2027.5)
ax.set_ylim(0, 100)

ax.set_xticks(years)
ax.set_ylabel("Share of total production (%)", fontsize=10)

ax.spines[["top", "right", "left"]].set_visible(False)
ax.spines["bottom"].set_color("#DDDDDD")

ax.grid(axis="y", color="#EEEEEE", linewidth=0.7)
ax.tick_params(axis="both", length=0, labelsize=9)

# Source
fig.text(
    0.10, 0.02,
    "Source: INEGI RAIAVL | Annual vehicle production by type, 2016–2025",
    fontsize=9,
    color="#666666"
)

plt.tight_layout(rect=[0, 0.05, 1, 0.94])
plt.show()
