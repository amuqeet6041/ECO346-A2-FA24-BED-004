import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path
from scipy.cluster.hierarchy import linkage, leaves_list
from scipy.spatial.distance import squareform


# --------------------------------------------------
# SETTINGS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
FIGURE_DIR = BASE_DIR / "figures"

ASSIGNED_COUNTRIES = ["MYS", "IND", "MWI", "MLT", "COG", "PAK"]

INDICATORS = [
    "gdppc_ppp",
    "life_exp",
    "u5mr",
    "ter_gross",
    "internet",
    "lfp_female",
    "fertility",
    "urban"
]

INDICATOR_LABELS = {
    "gdppc_ppp": "GDP per capita (log)",
    "life_exp": "Life expectancy",
    "u5mr": "Under-five mortality",
    "ter_gross": "Tertiary enrolment",
    "internet": "Internet usage",
    "lfp_female": "Female labour participation",
    "fertility": "Fertility",
    "urban": "Urban population"
}


# --------------------------------------------------
# LOAD PREPARED DATA
# --------------------------------------------------

file_path = DATA_DIR / "wdi_prepared.csv"

if not file_path.exists():
    raise FileNotFoundError(
        "Prepared WDI dataset not found. "
        "Run code/00_data_prep.py first."
    )

wdi = pd.read_csv(file_path)

if len(wdi) != 137:
    raise ValueError(
        f"Expected 137 countries, found {len(wdi)}"
    )

print("\n" + "=" * 65)
print("ECO346 ASSIGNMENT 2 - QUESTION 2")
print("INDICATOR CORRELATIONS AND COUNTRY PROFILES")
print("=" * 65)

print(f"\nCountries analysed: {len(wdi)}")


# --------------------------------------------------
# FIGURE 2A - SPEARMAN CORRELATION HEATMAP
# --------------------------------------------------

print("\nCalculating Spearman correlations...")

correlation_data = wdi[INDICATORS].copy()

# Log transformation of GDP per capita
if (correlation_data["gdppc_ppp"] <= 0).any():
    raise ValueError("GDP per capita must be positive before taking logs.")

correlation_data["gdppc_ppp"] = np.log(
    correlation_data["gdppc_ppp"]
)

# Rename indicators for presentation
correlation_data = correlation_data.rename(
    columns=INDICATOR_LABELS
)

# Calculate Spearman correlation matrix
correlation_matrix = correlation_data.corr(
    method="spearman"
)

# Reorder indicators using hierarchical clustering
distance_matrix = 1 - correlation_matrix

condensed_distance = squareform(
    distance_matrix.values,
    checks=False
)

linkage_matrix = linkage(
    condensed_distance,
    method="average",
    optimal_ordering=True
)

ordered_indices = leaves_list(linkage_matrix)

ordered_labels = correlation_matrix.columns[ordered_indices]

correlation_matrix = correlation_matrix.loc[
    ordered_labels, ordered_labels
]

# Display correlation matrix
print("\nSpearman Correlation Matrix:\n")
print(correlation_matrix.round(3).to_string())

# Identify the least correlated pair
upper_triangle = correlation_matrix.where(
    np.triu(
        np.ones(correlation_matrix.shape),
        k=1
    ).astype(bool)
)

least_correlated_pair = (
    upper_triangle.stack().abs().idxmin()
)

least_correlation = upper_triangle.loc[
    least_correlated_pair[0],
    least_correlated_pair[1]
]

print("\nLeast correlated indicator pair:")
print(
    f"{least_correlated_pair[0]} and "
    f"{least_correlated_pair[1]}: "
    f"{least_correlation:.3f}"
)

# Create heatmap
plt.figure(figsize=(11, 9))

sns.heatmap(
    correlation_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    center=0,
    vmin=-1,
    vmax=1,
    square=True,
    linewidths=0.5,
    cbar_kws={"label": "Spearman correlation"}
)

plt.title(
    "Spearman Correlation Between Development Indicators",
    fontsize=14,
    pad=15
)

plt.xticks(rotation=45, ha="right")
plt.yticks(rotation=0)

plt.tight_layout()

FIGURE_DIR.mkdir(parents=True, exist_ok=True)

figure_2a_path = (
    FIGURE_DIR / "figure2a_q2_correlation.svg"
)

plt.savefig(
    figure_2a_path,
    format="svg",
    bbox_inches="tight"
)

plt.close()

print(f"\nFigure 2a saved: {figure_2a_path}")


# --------------------------------------------------
# FIGURE 2B - COUNTRY DEVELOPMENT PROFILES
# --------------------------------------------------

print("\nPreparing country development profiles...")

# Normalize the six indicators using Q1 goalposts
scores = pd.DataFrame(index=wdi.index)

scores["gdppc_ppp"] = (
    np.log(wdi["gdppc_ppp"]) - np.log(100)
) / (
    np.log(75000) - np.log(100)
)

scores["life_exp"] = (
    wdi["life_exp"] - 20
) / (85 - 20)

scores["u5mr"] = (
    200 - wdi["u5mr"]
) / 200

scores["ter_gross"] = (
    wdi["ter_gross"] / 100
)

scores["internet"] = (
    wdi["internet"] / 100
)

scores["lfp_female"] = (
    wdi["lfp_female"] / 100
)

scores = scores.clip(0, 1)

# Add country information
profiles = pd.concat(
    [
        wdi[["iso3", "country"]],
        scores
    ],
    axis=1
)

# Select six assigned countries
profiles = profiles[
    profiles["iso3"].isin(ASSIGNED_COUNTRIES)
].copy()

if len(profiles) != 6:
    raise ValueError(
        f"Expected 6 assigned countries, found {len(profiles)}"
    )

print("\nSix Country Development Scores:\n")

print(
    profiles[
        ["iso3", "country"] +
        [
            "gdppc_ppp",
            "life_exp",
            "u5mr",
            "ter_gross",
            "internet",
            "lfp_female"
        ]
    ].round(3).to_string(index=False)
)

# Prepare parallel coordinates chart
profile_indicators = [
    "gdppc_ppp",
    "life_exp",
    "u5mr",
    "ter_gross",
    "internet",
    "lfp_female"
]

profile_labels = [
    "GDP per capita",
    "Life expectancy",
    "Under-five mortality",
    "Tertiary enrolment",
    "Internet usage",
    "Female labour participation"
]

x_positions = range(len(profile_indicators))

fig, ax = plt.subplots(figsize=(12, 7))

# Plot each country's profile
for _, row in profiles.iterrows():

    values = [
        row[indicator]
        for indicator in profile_indicators
    ]

    ax.plot(
        x_positions,
        values,
        marker="o",
        linewidth=2,
        markersize=6,
        label=row["country"]
    )

    # Direct country labels
    ax.annotate(
        row["country"],
        (5, values[-1]),
        xytext=(9, 0),
        textcoords="offset points",
        va="center",
        fontsize=9
    )

# Chart formatting
ax.set_xticks(list(x_positions))
ax.set_xticklabels(profile_labels, rotation=15, ha="right")

ax.set_ylim(-0.05, 1.05)
ax.set_xlim(-0.1, 5.8)

ax.set_ylabel("Normalized development score")

ax.set_title(
    "Development Profiles of Six Assigned Countries",
    fontsize=14,
    pad=15
)

ax.set_yticks(np.arange(0, 1.1, 0.1))
ax.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()

figure_2b_path = (
    FIGURE_DIR / "figure2b_q2_country_profiles.svg"
)

plt.savefig(
    figure_2b_path,
    format="svg",
    bbox_inches="tight"
)

plt.close()

print(f"\nFigure 2b saved: {figure_2b_path}")


# --------------------------------------------------
# COMPLETION
# --------------------------------------------------

print("\n" + "=" * 65)
print("QUESTION 2 ANALYSIS COMPLETED")
print("=" * 65)

print("\nGenerated figures:")
print("1. figure2a_q2_correlation.svg")
print("2. figure2b_q2_country_profiles.svg")
print("=" * 65)