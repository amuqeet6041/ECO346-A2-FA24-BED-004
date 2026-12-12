import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from statsmodels.tsa.filters.hp_filter import hpfilter


# --------------------------------------------------
# SETTINGS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
FIGURE_DIR = BASE_DIR / "figures"

FOCUS_COUNTRY = "MYS"

START_YEAR = 1950
END_YEAR = 2022

BASE_YEAR = 1950
HP_LAMBDA = 100
MOVING_AVERAGE_WINDOW = 5


# --------------------------------------------------
# LOAD PREPARED MPD DATA
# --------------------------------------------------

file_path = DATA_DIR / "mpd.csv"

if not file_path.exists():
    raise FileNotFoundError(
        "Prepared MPD dataset not found. "
        "Run code/00_data_prep.py first."
    )

mpd = pd.read_csv(file_path)

required_columns = ["countrycode", "year", "gdppc"]

missing_columns = [
    column for column in required_columns
    if column not in mpd.columns
]

if missing_columns:
    raise ValueError(
        f"Missing MPD columns: {missing_columns}"
    )


# --------------------------------------------------
# FILTER MALAYSIA
# --------------------------------------------------

malaysia = mpd[
    (mpd["countrycode"] == FOCUS_COUNTRY)
    & (mpd["year"].between(START_YEAR, END_YEAR))
].copy()

malaysia = malaysia.sort_values("year").reset_index(drop=True)

# Keep observations with valid GDP per capita
malaysia = malaysia.dropna(subset=["gdppc"])

# Check year coverage
expected_years = set(range(START_YEAR, END_YEAR + 1))
available_years = set(malaysia["year"])

missing_years = sorted(expected_years - available_years)

if missing_years:
    raise ValueError(
        f"Malaysia is missing years: {missing_years}"
    )

if (malaysia["gdppc"] <= 0).any():
    raise ValueError(
        "GDP per capita must be positive for logarithmic analysis."
    )

print("\n" + "=" * 65)
print("ECO346 ASSIGNMENT 2 - QUESTION 3")
print("MALAYSIA LONG-RUN ECONOMIC GROWTH")
print("=" * 65)

print(f"\nCountry: Malaysia ({FOCUS_COUNTRY})")
print(f"Period: {START_YEAR}–{END_YEAR}")
print(f"Observations: {len(malaysia)}")


# --------------------------------------------------
# CALCULATE SERIES
# --------------------------------------------------

# Natural logarithm of GDP per capita
malaysia["log_gdppc"] = np.log(malaysia["gdppc"])

# Indexed GDP per capita
base_value = malaysia.loc[
    malaysia["year"] == BASE_YEAR,
    "gdppc"
].iloc[0]

malaysia["index_gdppc"] = (
    malaysia["gdppc"] / base_value
) * 100

# Centred five-year moving average of log GDP
malaysia["moving_average"] = (
    malaysia["log_gdppc"]
    .rolling(
        window=MOVING_AVERAGE_WINDOW,
        center=True
    )
    .mean()
)

# Hodrick-Prescott trend
cycle, trend = hpfilter(
    malaysia["log_gdppc"],
    lamb=HP_LAMBDA
)

malaysia["hp_trend"] = trend


# --------------------------------------------------
# CALCULATE AVERAGE ANNUAL LOG GROWTH
# --------------------------------------------------

gdp_1950 = malaysia.loc[
    malaysia["year"] == START_YEAR,
    "gdppc"
].iloc[0]

gdp_2022 = malaysia.loc[
    malaysia["year"] == END_YEAR,
    "gdppc"
].iloc[0]

annual_growth = (
    100
    * (np.log(gdp_2022) - np.log(gdp_1950))
    / (END_YEAR - START_YEAR)
)


# --------------------------------------------------
# DISPLAY NUMERICAL RESULTS
# --------------------------------------------------

print("\nGDP PER CAPITA RESULTS")
print("-" * 45)

print(f"GDP per capita in 1950 : {gdp_1950:,.2f}")
print(f"GDP per capita in 2022 : {gdp_2022:,.2f}")

print(f"Base year              : {BASE_YEAR}")
print(f"Base-year index        : 100")

print(
    f"Annual log growth      : {annual_growth:.2f}%"
)

# Compare moving average and HP trend in 2018–2022
comparison = malaysia[
    malaysia["year"].between(2018, 2022)
][
    ["year", "log_gdppc", "moving_average", "hp_trend"]
]

print("\n2018–2022 TREND COMPARISON")
print("-" * 65)

print(comparison.round(4).to_string(index=False))


# --------------------------------------------------
# FIGURE 3 - FOUR-PANEL GDP PER CAPITA ANALYSIS
# --------------------------------------------------

print("\nGenerating Figure 3...")

fig, axes = plt.subplots(
    2,
    2,
    figsize=(15, 10)
)

# Panel 1: Linear GDP per capita
axes[0, 0].plot(
    malaysia["year"],
    malaysia["gdppc"],
    linewidth=2
)

axes[0, 0].set_title(
    "(a) GDP per Capita - Linear Scale"
)

axes[0, 0].set_xlabel("Year")
axes[0, 0].set_ylabel("GDP per capita")
axes[0, 0].grid(alpha=0.3)


# Panel 2: Log GDP per capita
axes[0, 1].plot(
    malaysia["year"],
    malaysia["log_gdppc"],
    linewidth=2
)

axes[0, 1].set_title(
    "(b) GDP per Capita - Log Scale"
)

axes[0, 1].set_xlabel("Year")
axes[0, 1].set_ylabel("Log GDP per capita")
axes[0, 1].grid(alpha=0.3)


# Panel 3: Indexed GDP per capita
axes[1, 0].plot(
    malaysia["year"],
    malaysia["index_gdppc"],
    linewidth=2
)

axes[1, 0].axhline(
    100,
    linestyle="--",
    alpha=0.7
)

axes[1, 0].set_title(
    f"(c) GDP per Capita Index (Base Year: {BASE_YEAR}=100)"
)

axes[1, 0].set_xlabel("Year")
axes[1, 0].set_ylabel("Index")
axes[1, 0].grid(alpha=0.3)


# Panel 4: Log GDP, Moving Average and HP Trend
axes[1, 1].plot(
    malaysia["year"],
    malaysia["log_gdppc"],
    label="Log GDP per capita",
    alpha=0.5
)

axes[1, 1].plot(
    malaysia["year"],
    malaysia["moving_average"],
    label="Centred 5-year Moving Average",
    linewidth=2
)

axes[1, 1].plot(
    malaysia["year"],
    malaysia["hp_trend"],
    label=f"HP Trend (λ={HP_LAMBDA})",
    linewidth=2
)

axes[1, 1].set_title(
    "(d) Moving Average and HP Trend"
)

axes[1, 1].set_xlabel("Year")
axes[1, 1].set_ylabel("Log GDP per capita")
axes[1, 1].legend(fontsize=8)
axes[1, 1].grid(alpha=0.3)


# Overall title
fig.suptitle(
    "Malaysia: GDP per Capita, 1950–2022",
    fontsize=16,
    y=1.02
)

plt.tight_layout()

FIGURE_DIR.mkdir(parents=True, exist_ok=True)

figure_path = (
    FIGURE_DIR / "figure3_q3_malaysia_gdp.svg"
)

plt.savefig(
    figure_path,
    format="svg",
    bbox_inches="tight"
)

plt.close()


# --------------------------------------------------
# COMPLETION
# --------------------------------------------------

print(f"\nFigure 3 saved: {figure_path}")

print("\n" + "=" * 65)
print("QUESTION 3 ANALYSIS COMPLETED")
print("=" * 65)

print("\nGenerated figure:")
print("figure3_q3_malaysia_gdp.svg")

print("=" * 65)