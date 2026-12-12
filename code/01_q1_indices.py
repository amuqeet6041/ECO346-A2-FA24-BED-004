import pandas as pd
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt

# --------------------------------------------------
# SETTINGS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

ASSIGNED_COUNTRIES = ["MYS", "IND", "MWI", "MLT", "COG", "PAK"]

FIRST_FIVE = [
    "gdppc_ppp",
    "life_exp",
    "u5mr",
    "ter_gross",
    "internet"
]

ALL_SIX = FIRST_FIVE + ["lfp_female"]


# --------------------------------------------------
# LOAD PREPARED DATA
# --------------------------------------------------

file_path = DATA_DIR / "wdi_prepared.csv"

if not file_path.exists():
    raise FileNotFoundError(
        "Prepared WDI dataset not found. "
        "Run code/00_data_prep.py first."
    )

wdi_prepared = pd.read_csv(file_path)


# --------------------------------------------------
# CALCULATE GOALPOST SCORES
# --------------------------------------------------

scores = pd.DataFrame(index=wdi_prepared.index)

# GDP per capita PPP (log scale)
scores["gdppc_ppp"] = (
    np.log(wdi_prepared["gdppc_ppp"]) - np.log(100)
) / (
    np.log(75000) - np.log(100)
)

# Life expectancy
scores["life_exp"] = (
    wdi_prepared["life_exp"] - 20
) / (85 - 20)

# Under-five mortality (reversed)
scores["u5mr"] = (
    200 - wdi_prepared["u5mr"]
) / 200

# Tertiary enrolment
scores["ter_gross"] = (
    wdi_prepared["ter_gross"] / 100
)

# Internet usage
scores["internet"] = (
    wdi_prepared["internet"] / 100
)

# Female labour force participation
scores["lfp_female"] = (
    wdi_prepared["lfp_female"] / 100
)

# Restrict all scores to 0–1
scores = scores.clip(0, 1)


# --------------------------------------------------
# CALCULATE THREE DEVELOPMENT INDICES
# --------------------------------------------------

# I1: Arithmetic mean of first five indicators
scores["I1"] = scores[FIRST_FIVE].mean(axis=1)

# I2: Geometric mean of first five indicators
scores["I2"] = scores[FIRST_FIVE].prod(axis=1) ** (1 / 5)

# I3: Arithmetic mean of all six indicators
scores["I3"] = scores[ALL_SIX].mean(axis=1)


# --------------------------------------------------
# CREATE RESULTS AND RANKINGS
# --------------------------------------------------

results = wdi_prepared[["iso3", "country"]].copy()

for index in ["I1", "I2", "I3"]:

    results[index] = scores[index]

    results[f"Rank_{index}"] = (
        results[index]
        .rank(ascending=False, method="min")
        .astype(int)
    )


# --------------------------------------------------
# DISPLAY ASSIGNED COUNTRIES
# --------------------------------------------------

assigned_results = results[
    results["iso3"].isin(ASSIGNED_COUNTRIES)
].copy()

assigned_results = assigned_results.sort_values("Rank_I1")

print("\n" + "=" * 75)
print("ECO346 ASSIGNMENT 2 - QUESTION 1")
print("DEVELOPMENT INDICES AND COUNTRY RANKINGS")
print("=" * 75)

print("\nAssigned Countries:\n")

print(
    assigned_results[
        [
            "iso3",
            "country",
            "I1",
            "Rank_I1",
            "I2",
            "Rank_I2",
            "I3",
            "Rank_I3"
        ]
    ].round(4).to_string(index=False)
)


# --------------------------------------------------
# TOP FIVE COUNTRIES UNDER EACH INDEX
# --------------------------------------------------

for index in ["I1", "I2", "I3"]:

    print(f"\nTop Five Countries - {index}:\n")

    top_five = results.sort_values(
        f"Rank_{index}"
    ).head(5)

    print(
        top_five[
            ["country", index, f"Rank_{index}"]
        ].round(4).to_string(index=False)
    )


# --------------------------------------------------
# RANKING SENSITIVITY ANALYSIS
# --------------------------------------------------

results["Change_I1_I2"] = (
    results["Rank_I2"] - results["Rank_I1"]
).abs()

results["Change_I1_I3"] = (
    results["Rank_I3"] - results["Rank_I1"]
).abs()

average_change_I1_I2 = results["Change_I1_I2"].mean()
average_change_I1_I3 = results["Change_I1_I3"].mean()

print("\n" + "=" * 75)
print("RANKING SENSITIVITY ANALYSIS")
print("=" * 75)

print(
    f"\nAverage rank change (I1 to I2): "
    f"{average_change_I1_I2:.2f}"
)

print(
    f"Average rank change (I1 to I3): "
    f"{average_change_I1_I3:.2f}"
)

# Spearman rank correlations
rank_correlations = results[
    ["Rank_I1", "Rank_I2", "Rank_I3"]
].corr(method="spearman")

print("\nSpearman Rank Correlations:\n")
print(rank_correlations.round(3).to_string())


# --------------------------------------------------
# ASSIGNED COUNTRIES - RANK CHANGES
# --------------------------------------------------

print("\nAssigned Countries - Rank Changes:\n")

print(
    assigned_results[
        ["iso3", "country", "Rank_I1", "Rank_I2", "Rank_I3"]
    ].merge(
        results[
            ["iso3", "Change_I1_I2", "Change_I1_I3"]
        ],
        on="iso3"
    ).to_string(index=False)
)

print("\n" + "=" * 75)
print("QUESTION 1 ANALYSIS COMPLETED")
print("=" * 75)
# --------------------------------------------------
# Q1 FIGURE 1 - COUNTRY RANKING SLOPEGRAPH
# --------------------------------------------------

print("\nGenerating Figure 1...")

# Select the six assigned countries
plot_data = results[
    results["iso3"].isin(ASSIGNED_COUNTRIES)
].copy()

# Create figure
fig, ax = plt.subplots(figsize=(10, 7))

x_positions = [0, 1, 2]
rank_columns = ["Rank_I1", "Rank_I2", "Rank_I3"]
labels = ["I1: Arithmetic Mean", "I2: Geometric Mean", "I3: Six Indicators"]

# Plot each country's ranking
for _, row in plot_data.iterrows():

    ranks = [row[column] for column in rank_columns]

    ax.plot(
        x_positions,
        ranks,
        marker="o",
        linewidth=2,
        markersize=7,
        label=row["country"]
    )

    # Direct country labels
    ax.annotate(
        row["country"],
        (2, ranks[2]),
        xytext=(10, 0),
        textcoords="offset points",
        va="center",
        fontsize=9
    )

# Chart formatting
ax.set_xticks(x_positions)
ax.set_xticklabels(labels)

ax.set_ylabel("Country Ranking")
ax.set_title(
    "Changes in Country Rankings Across Development Indices",
    fontsize=13,
    pad=15
)

# Rank 1 should appear at the top
ax.invert_yaxis()

ax.set_yticks(range(0, 138, 10))
ax.set_ylim(137, 1)

ax.grid(axis="y", linestyle="--", alpha=0.4)

# Leave space for direct labels
ax.set_xlim(-0.1, 2.8)

plt.tight_layout()

# Save as SVG
FIGURE_DIR = BASE_DIR / "figures"
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

figure_path = FIGURE_DIR / "figure1_q1_rankings.svg"

plt.savefig(
    figure_path,
    format="svg",
    bbox_inches="tight"
)

plt.close()

print(f"Figure 1 saved: {figure_path}")