# ================================================================
# ECO346 ASSIGNMENT 2 - QUESTION 4
# LONG-RUN GROWTH AND CONVERGENCE
# ================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


# ------------------------------------------------
# 1. PATHS AND SETTINGS
# ------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "processed"
FIGURE_DIR = BASE_DIR / "figures"

START_YEAR = 1950
END_YEAR = 2022

SELECTED_COUNTRIES = [
    "MYS", "IND", "MWI", "MLT", "COG", "PAK"
]

EXCLUDED_COUNTRIES = [
    "RUS", "SUN", "CSK", "YUG"
]

FIGURE_DIR.mkdir(parents=True, exist_ok=True)


# ------------------------------------------------
# 2. LOAD AND PREPARE DATA
# ------------------------------------------------

mpd = pd.read_csv(DATA_DIR / "mpd.csv")

required_columns = ["countrycode", "country", "year", "gdppc"]

missing_columns = [
    column for column in required_columns
    if column not in mpd.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

mpd = mpd[
    mpd["year"].between(START_YEAR, END_YEAR)
].copy()

mpd = mpd[
    ~mpd["countrycode"].isin(EXCLUDED_COUNTRIES)
].copy()

mpd["gdppc"] = pd.to_numeric(
    mpd["gdppc"], errors="coerce"
)

mpd = mpd.dropna(subset=["gdppc"])

mpd = mpd[mpd["gdppc"] > 0].copy()

# Keep only countries with observations in all 73 years.
year_counts = mpd.groupby("countrycode")["year"].nunique()

complete_countries = year_counts[
    year_counts == (END_YEAR - START_YEAR + 1)
].index

panel = mpd[
    mpd["countrycode"].isin(complete_countries)
].copy()

panel = panel.sort_values(
    ["countrycode", "year"]
)

# Check for duplicate country-year observations.
if panel.duplicated(["countrycode", "year"]).any():
    raise ValueError("Duplicate country-year observations found.")

# Confirm the expected panel size.
country_count = panel["countrycode"].nunique()

if country_count != 141:
    raise ValueError(
        f"Expected 141 complete countries, found {country_count}."
    )

# Confirm all six selected countries are present.
missing_selected = [
    code for code in SELECTED_COUNTRIES
    if code not in panel["countrycode"].unique()
]

if missing_selected:
    raise ValueError(
        f"Selected countries missing from panel: {missing_selected}"
    )

panel["log_gdppc"] = np.log(panel["gdppc"])


# ------------------------------------------------
# 3. PREPARE COUNTRY NAMES AND WIDE DATA
# ------------------------------------------------

country_names = (
    panel.groupby("countrycode")["country"]
    .first()
    .to_dict()
)

wide_gdp = panel.pivot(
    index="year",
    columns="countrycode",
    values="gdppc"
)

wide_log = panel.pivot(
    index="year",
    columns="countrycode",
    values="log_gdppc"
)

selected_names = {
    code: country_names[code]
    for code in SELECTED_COUNTRIES
}


# ------------------------------------------------
# 4. FIGURE 4a - LONG-RUN GDP PER CAPITA PATHS
# ------------------------------------------------

print("\nGenerating Figure 4a...")

fig, ax = plt.subplots(figsize=(13, 7))

# Plot all 141 countries in the background.
for code in wide_log.columns:
    ax.plot(
        wide_log.index,
        wide_log[code],
        color="grey",
        alpha=0.25,
        linewidth=0.8
    )

# Highlight the six selected countries.
for code in SELECTED_COUNTRIES:
    ax.plot(
        wide_log.index,
        wide_log[code],
        linewidth=2,
        label=selected_names[code]
    )

    # Label each selected country at the right end.
    ax.text(
        END_YEAR + 0.7,
        wide_log.loc[END_YEAR, code],
        selected_names[code],
        fontsize=9,
        va="center"
    )

ax.set_title(
    "Long-Run GDP per Capita: 141 Countries (1950–2022)"
)

ax.set_xlabel("Year")
ax.set_ylabel("Log GDP per Capita")

ax.set_xlim(START_YEAR, END_YEAR + 12)
ax.grid(alpha=0.2)

plt.tight_layout()

fig.savefig(
    FIGURE_DIR / "figure4a_q4_long_run_paths.svg",
    format="svg",
    bbox_inches="tight"
)

plt.close(fig)

print("Figure 4a saved.")


# ------------------------------------------------
# 5. FIGURE 4b - GDP DOUBLING EVENT STUDY
# ------------------------------------------------

print("\nGenerating Figure 4b...")

doubling_years = {}

fig, ax = plt.subplots(figsize=(12, 7))

for code in SELECTED_COUNTRIES:

    country_data = wide_gdp[code].dropna()

    base_gdp = country_data.loc[START_YEAR]
    doubling_threshold = 2 * base_gdp

    # Find the first year GDP reaches at least twice
    # its 1950 level.
    doubled = country_data[
        country_data >= doubling_threshold
    ]

    if doubled.empty:
        doubling_years[code] = None
        print(
            f"{selected_names[code]}: "
            "Did not double by 2022."
        )
        continue

    doubling_year = int(doubled.index.min())
    doubling_years[code] = doubling_year

    # Event time: year relative to doubling year.
    event_data = country_data.copy()

    event_data.index = event_data.index - doubling_year

    # Keep event time from -10 to +25.
    event_data = event_data.loc[-10:25]

    # Rebase GDP to 100 in the doubling year.
    event_base = country_data.loc[doubling_year]

    event_index = (event_data / event_base) * 100

    ax.plot(
        event_index.index,
        event_index.values,
        linewidth=2,
        label=selected_names[code]
    )

ax.axvline(
    0,
    linestyle="--",
    linewidth=1,
    label="Doubling year (t=0)"
)

ax.axhline(
    100,
    linestyle=":",
    linewidth=1
)

ax.set_title(
    "GDP per Capita Around the Year of Doubling"
)

ax.set_xlabel("Years Relative to Doubling Year")
ax.set_ylabel("GDP per Capita Index (Doubling Year = 100)")

ax.set_xlim(-10, 25)
ax.grid(alpha=0.2)
ax.legend()

plt.tight_layout()

fig.savefig(
    FIGURE_DIR / "figure4b_q4_doubling_event.svg",
    format="svg",
    bbox_inches="tight"
)

plt.close(fig)

print("Figure 4b saved.")


# ------------------------------------------------
# 6. FIGURE 4c - GDP DISPERSION
# ------------------------------------------------

print("\nGenerating Figure 4c...")

# Standard deviation of log GDP per capita.
# ddof=0 treats each group as the complete population
# being described.

selected_log = wide_log[SELECTED_COUNTRIES]

sd_selected = selected_log.std(
    axis=1,
    ddof=0
)

sd_all = wide_log.std(
    axis=1,
    ddof=0
)

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(
    sd_selected.index,
    sd_selected.values,
    linewidth=2,
    label="Six Selected Countries"
)

ax.plot(
    sd_all.index,
    sd_all.values,
    linewidth=2,
    label="All 141 Countries"
)

ax.set_title(
    "Dispersion in Log GDP per Capita (1950–2022)"
)

ax.set_xlabel("Year")
ax.set_ylabel("Standard Deviation of Log GDP per Capita")

ax.grid(alpha=0.2)
ax.legend()

plt.tight_layout()

fig.savefig(
    FIGURE_DIR / "figure4c_q4_gdp_dispersion.svg",
    format="svg",
    bbox_inches="tight"
)

plt.close(fig)

print("Figure 4c saved.")


# ------------------------------------------------
# 7. REPORT REQUIRED RESULTS
# ------------------------------------------------

print("\n" + "=" * 65)
print("ECO346 ASSIGNMENT 2 - QUESTION 4 RESULTS")
print("=" * 65)

print(f"\nComplete countries: {country_count}")
print(f"Period: {START_YEAR}–{END_YEAR}")
print(f"Observations per country: {END_YEAR - START_YEAR + 1}")

print("\nGDP DOUBLING YEARS")
print("-" * 45)

for code in SELECTED_COUNTRIES:
    year = doubling_years.get(code)

    if year is None:
        result = "Not doubled by 2022"
    else:
        result = str(year)

    print(f"{selected_names[code]:25s}: {result}")

# Malaysia's doubling year.
malaysia_doubling = doubling_years["MYS"]

print("\nMALAYSIA RESULT")
print("-" * 45)

if malaysia_doubling is None:
    print("Malaysia did not double its 1950 GDP per capita by 2022.")
else:
    print(f"Malaysia doubling year: {malaysia_doubling}")

print("\nSTANDARD DEVIATION OF LOG GDP PER CAPITA")
print("-" * 65)

for year in [1950, 2022]:
    print(
        f"{year} | "
        f"Six countries: {sd_selected.loc[year]:.4f} | "
        f"All 141 countries: {sd_all.loc[year]:.4f}"
    )

print("\n" + "=" * 65)
print("QUESTION 4 ANALYSIS COMPLETED")
print("=" * 65)

print("\nGenerated figures:")
print("figure4a_q4_long_run_paths.svg")
print("figure4b_q4_doubling_event.svg")
print("figure4c_q4_gdp_dispersion.svg")

print("=" * 65)
