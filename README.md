# ECO346 — Assignment 2
## Data Visualization Techniques for Economists

**Long-Run Economic Development, Country Comparisons, and Growth Convergence**

---

## 📋 Assignment Information

| Detail | Information |
|---|---|
| Course | ECO346 — Data Visualization Techniques for Economists |
| Assignment | Assignment 2 |
| Semester | Fall 2026 |
| Registration Number | FA24-BED-004 |
| Section | B |
| Programming Language | Python |
| Focus Country | Malaysia (MYS) |
| Assignment Period | 1950–2022 |

---

## 🌍 Project Overview

This project examines economic development, living standards, and long-run growth patterns using international economic datasets.

The analysis combines data from the **World Development Indicators (WDI)** and the **Maddison Project Database (MPD)** to investigate differences in development across countries and changes in economic performance over time.

The assignment is divided into four questions:

1. **Composite Development Indices:** Constructing and comparing three development indices using alternative aggregation methods and indicator choices.
2. **Correlation and Country Profiles:** Examining relationships between development indicators and comparing six selected countries.
3. **Malaysia's Long-Run Economic Growth:** Analysing Malaysia's GDP per capita from 1950 to 2022 using different visualization and trend methods.
4. **Long-Run Growth and Convergence:** Comparing economic growth paths, GDP doubling years, and income dispersion across countries.

The analysis uses Python for data preparation, statistical calculations, and visualization.

---

# 📁 Project Structure

```text
ECO346-A2-FA24-BED-004/
│
├── code/
│   ├── 00_data_prep.py
│   ├── 01_q1_indices.py
│   ├── 02_q2_analysis.py
│   ├── 03_q3_analysis.py
│   └── 04_q4_analysis.py
│
├── data/
│   └── processed/
│       ├── wdi_prepared.csv
│       ├── mpd.csv
│       └── countries.csv
│
├── figures/
│   ├── figure1_q1_rankings.svg
│   ├── figure2a_q2_correlation.svg
│   ├── figure2b_q2_country_profiles.svg
│   ├── figure3_q3_malaysia_gdp.svg
│   ├── figure4a_q4_long_run_paths.svg
│   ├── figure4b_q4_doubling_event.svg
│   └── figure4c_q4_gdp_dispersion.svg
│
├── .gitignore
└── README.md
```

**Note:** The `data/processed/` directory contains locally generated datasets and is excluded from version control through `.gitignore`. The original datasets are downloaded directly from the course GitHub repository by the data preparation script.

---

# 📊 Data Sources

The project uses the following datasets:

| Dataset | Source |
|---|---|
| World Development Indicators | [WDI Multi-Country Dataset](https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/wdi_multi.csv) |
| Country Information | [Countries Dataset](https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/countries.csv) |
| Maddison Project Database | [MPD 2023 Dataset](https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/mpd2023.csv) |

### Country Selection

The analysis focuses on six countries:

| Country | ISO3 Code | Role |
|---|---|---|
| Malaysia | MYS | Focus country |
| India | IND | Assigned country |
| Malawi | MWI | Assigned country |
| Malta | MLT | Assigned country |
| Republic of Congo | COG | Assigned country |
| Pakistan | PAK | Common benchmark |

---

# ⚙️ Data Preparation and Methodology

The project uses a separate data preparation script to avoid repeatedly downloading and processing the original datasets.

### Data Preparation

The script `00_data_prep.py`:

- Downloads the original datasets directly from the course GitHub repository.
- Prepares the WDI dataset using the latest available observations between 2019 and 2024 for each indicator.
- Retains countries with complete observations for all eight indicators.
- Saves the prepared datasets inside `data/processed/`.

The prepared WDI dataset contains **137 countries**.

The MPD dataset is retained for the historical analysis in Questions 3 and 4.

### Data Reuse

The remaining question scripts read the prepared CSV files directly. They do not import or execute the data preparation script.

This ensures that data preparation is performed separately from the individual question analyses.

---

# QUESTION 1 — Composite Development Indices

## Objective

The first question constructs three composite development indices to compare the development performance of 137 countries.

The analysis investigates whether changing the aggregation method or changing the indicators has a greater effect on country rankings.

## Indicators Used

Six indicators are used:

| Indicator | Measurement | Direction |
|---|---|---|
| GDP per capita (PPP) | Economic prosperity | Higher is better |
| Life expectancy | Years | Higher is better |
| Under-five mortality | Mortality rate | Lower is better |
| Tertiary enrolment | Gross enrolment rate | Higher is better |
| Internet usage | Percentage of population | Higher is better |
| Female labour force participation | Percentage of female population | Higher is better |

## Goalpost Normalization

Each indicator is normalized using fixed goalposts.

| Indicator | Minimum | Maximum |
|---|---:|---:|
| GDP per capita (PPP), logarithmic scale | ln(100) | ln(75,000) |
| Life expectancy | 20 | 85 |
| Under-five mortality | 200 | 0 |
| Tertiary enrolment | 0 | 100 |
| Internet usage | 0 | 100 |
| Female labour force participation | 0 | 100 |

The normalized scores are restricted to the interval [0, 1].

GDP per capita is first transformed using the natural logarithm. Under-five mortality is reversed so that a higher normalized score represents better development.

## Index Construction

Three indices are constructed:

- **I1 — Arithmetic Mean:** The arithmetic mean of the first five normalized indicators.
- **I2 — Geometric Mean:** The geometric mean of the same five normalized indicators.
- **I3 — Extended Arithmetic Mean:** The arithmetic mean of all six normalized indicators, including female labour force participation.

Countries are ranked in descending order, with Rank 1 representing the highest development score.

## Results

### Rankings of the Six Selected Countries

| Country | I1 Rank | I2 Rank | I3 Rank |
|---|---:|---:|---:|
| Malta | 19 | 19 | 17 |
| Malaysia | 63 | 71 | 63 |
| India | 103 | 98 | 107 |
| Pakistan | 116 | 117 | 128 |
| Republic of Congo | 119 | 119 | 114 |
| Malawi | 132 | 134 | 133 |

### Ranking Sensitivity

| Comparison | Average Absolute Rank Change |
|---|---:|
| I1 → I2 | 2.51 |
| I1 → I3 | 4.38 |

### Spearman Rank Correlations

| Comparison | Correlation |
|---|---:|
| I1 and I2 | 0.993 |
| I1 and I3 | 0.989 |
| I2 and I3 | 0.982 |

## Figure 1 — Country Ranking Comparison

![Figure 1: Country Ranking Comparison](figures/figure1_q1_rankings.svg)

**File:** `figures/figure1_q1_rankings.svg`

The figure compares the rankings of the six selected countries across the three development indices.

## Interpretation

Changing the indicators has a greater effect on country rankings than changing the aggregation method. The average absolute rank change is 4.38 when moving from I1 to I3, compared with 2.51 when moving from I1 to I2. This suggests that the choice of development indicators matters more than the choice between arithmetic and geometric aggregation. The high Spearman correlations (0.993 between I1 and I2 and 0.989 between I1 and I3) show that the overall rankings remain highly consistent. Malaysia ranks 63rd under I1, 71st under I2, and 63rd under I3. One limitation is that fixed goalposts and equal indicator weights may not fully capture differences in national development priorities.

---

# QUESTION 2 — Correlation and Country Profiles

## Objective

The second question examines relationships between eight development indicators across 137 countries.

It also compares the development profiles of the six selected countries using normalized indicator scores.

## Indicators Used

The correlation analysis includes:

1. GDP per capita (PPP)
2. Life expectancy
3. Under-five mortality
4. Tertiary enrolment
5. Internet usage
6. Female labour force participation
7. Fertility
8. Urban population

GDP per capita is transformed using the natural logarithm before calculating the correlations.

Spearman rank correlation is used to examine the strength and direction of relationships between indicators.

## Figure 2a — Indicator Correlation Heatmap

![Figure 2a: Indicator Correlation Heatmap](figures/figure2a_q2_correlation.svg)

**File:** `figures/figure2a_q2_correlation.svg`

The heatmap presents Spearman correlations between all eight indicators. Hierarchical clustering is used to organize indicators according to their relationships.

### Least Correlated Indicators

The least correlated pair is:

| Indicator Pair | Spearman Correlation |
|---|---:|
| Female labour force participation and Urban population | 0.001 |

This indicates an almost negligible monotonic relationship between the two indicators across the 137 countries.

Other notable relationships include:

| Indicator Pair | Spearman Correlation |
|---|---:|
| GDP per capita and Internet usage | 0.862 |
| GDP per capita and Life expectancy | 0.861 |
| Life expectancy and Under-five mortality | -0.879 |
| Fertility and Under-five mortality | 0.827 |

## Figure 2b — Country Development Profiles

![Figure 2b: Country Development Profiles](figures/figure2b_q2_country_profiles.svg)

**File:** `figures/figure2b_q2_country_profiles.svg`

The parallel coordinates chart compares the six selected countries across the six normalized development indicators.

### Normalized Country Profiles

| Country | GDP per Capita | Life Expectancy | Under-five Mortality | Tertiary Enrolment | Internet | Female Labour Participation |
|---|---:|---:|---:|---:|---:|---:|
| Republic of Congo | 0.622 | 0.708 | 0.804 | 0.104 | 0.473 | 0.656 |
| India | 0.687 | 0.804 | 0.867 | 0.344 | 0.649 | 0.324 |
| Malawi | 0.422 | 0.732 | 0.756 | 0.027 | 0.190 | 0.585 |
| Malaysia | 0.881 | 0.874 | 0.958 | 0.385 | 0.980 | 0.516 |
| Malta | 0.972 | 0.969 | 0.973 | 0.805 | 0.939 | 0.559 |
| Pakistan | 0.605 | 0.735 | 0.720 | 0.109 | 0.573 | 0.240 |

## Interpretation

Female labour force participation and urban population have the weakest relationship, with a Spearman correlation of 0.001. This suggests that higher urbanization does not necessarily correspond to higher female labour force participation across countries. GDP per capita is strongly positively associated with internet usage (0.862) and life expectancy (0.861), while life expectancy has a strong negative relationship with under-five mortality (-0.879). Among the selected countries, Malta performs strongly across most indicators, while Malaysia has particularly high internet usage. Malawi and Pakistan show relatively low tertiary enrolment. The heatmap is appropriate for identifying relationships across many indicators, while parallel coordinates allow the six countries' development profiles to be compared simultaneously. These are cross-country associations and should not be interpreted as causal relationships.

---

# QUESTION 3 — Malaysia's Long-Run Economic Growth

## Objective

The third question examines Malaysia's GDP per capita from 1950 to 2022 using the Maddison Project Database.

Four visualizations are used to understand economic growth in both levels and logarithmic terms, changes relative to a base year, and long-run trends.

## Data and Period

| Detail | Value |
|---|---:|
| Country | Malaysia (MYS) |
| Starting Year | 1950 |
| Ending Year | 2022 |
| Total Observations | 73 |
| Base Year | 1950 |

## GDP per Capita Results

| Measure | Value |
|---|---:|
| GDP per capita in 1950 | 2,485.00 |
| GDP per capita in 2022 | 26,628.71 |
| Base-year index | 100 |
| Annualized log growth | **3.29%** |

Annualized log growth is calculated as:

\[
g = \frac{100}{72}
\left[\ln(Y_{2022})-\ln(Y_{1950})\right]
\]

## Figure 3 — Malaysia's GDP per Capita (1950–2022)

![Figure 3: Malaysia's Long-Run GDP per Capita](figures/figure3_q3_malaysia_gdp.svg)

**File:** `figures/figure3_q3_malaysia_gdp.svg`

The figure contains four panels:

1. **Linear GDP per Capita:** Shows the absolute increase in GDP per capita over time.
2. **Log GDP per Capita:** Shows proportional changes and makes long-run growth patterns easier to compare.
3. **Indexed GDP per Capita:** Expresses GDP per capita relative to the 1950 base year, set equal to 100.
4. **Moving Average and HP Trend:** Compares the logarithmic GDP series with a centered five-year moving average and a Hodrick–Prescott trend using λ = 100.

## Trend Comparison: 2018–2022

| Year | Log GDP per Capita | Centered 5-Year Moving Average | HP Trend |
|---|---:|---:|---:|
| 2018 | 10.1336 | 10.1098 | 10.0974 |
| 2019 | 10.1653 | 10.1224 | 10.1216 |
| 2020 | 10.0974 | 10.1407 | 10.1444 |
| 2021 | 10.1172 | N/A | 10.1668 |
| 2022 | 10.1897 | N/A | 10.1891 |

The centered moving average has missing values at the final two years because a centered five-year window requires two future observations.

## Interpretation

Malaysia's GDP per capita increased from 2,485.00 in 1950 to 26,628.71 in 2022, representing annualized log growth of 3.29%. The linear chart emphasizes the absolute increase in income, while the logarithmic chart makes proportional growth easier to observe over the long period. The indexed chart uses 1950 as the base year (100), showing how GDP per capita changed relative to its initial level. In 2018–2022, the centered moving average smooths short-term fluctuations but cannot provide values for the final two years because future observations are unavailable. The HP trend, using λ = 100, provides a smooth estimate through 2022. The two methods therefore offer different ways of examining the underlying growth pattern.

---

# QUESTION 4 — Long-Run Growth and Convergence

## Objective

The fourth question examines long-run GDP per capita paths, doubling years, and income dispersion across countries from 1950 to 2022.

The analysis uses a balanced panel of countries with complete GDP per capita observations for all 73 years.

## Data Preparation

The following countries are excluded from the panel:

- Russia (RUS)
- Soviet Union (SUN)
- Czechoslovakia (CSK)
- Yugoslavia (YUG)

Only countries with observations in every year from 1950 to 2022 are retained.

| Detail | Value |
|---|---:|
| Complete Countries | 141 |
| Starting Year | 1950 |
| Ending Year | 2022 |
| Observations per Country | 73 |
| Total Country-Year Observations | 10,293 |

## Figure 4a — Long-Run GDP per Capita Paths

![Figure 4a: Long-Run GDP per Capita Paths](figures/figure4a_q4_long_run_paths.svg)

**File:** `figures/figure4a_q4_long_run_paths.svg`

The figure displays the logarithm of GDP per capita for all 141 countries. The six selected countries are highlighted against the grey background lines.

This visualization allows comparisons of long-run income levels and growth trajectories.

## Figure 4b — GDP Doubling Event Study

![Figure 4b: GDP Doubling Event Study](figures/figure4b_q4_doubling_event.svg)

**File:** `figures/figure4b_q4_doubling_event.svg`

For each selected country, the first year in which GDP per capita reaches at least twice its 1950 level is identified.

That year is treated as event time zero (t = 0), and GDP per capita is indexed to 100 in that year.

The figure compares economic growth patterns during the ten years before and up to 25 years after the doubling year, subject to available observations.

### GDP Doubling Years

| Country | First Doubling Year |
|---|---:|
| Malaysia | **1978** |
| India | 1989 |
| Malawi | 2009 |
| Malta | 1968 |
| Republic of Congo | 1981 |
| Pakistan | 1983 |

Malaysia's GDP per capita first doubled its 1950 level in **1978**.

## Figure 4c — Dispersion in Log GDP per Capita

![Figure 4c: GDP per Capita Dispersion](figures/figure4c_q4_gdp_dispersion.svg)

**File:** `figures/figure4c_q4_gdp_dispersion.svg`

This figure compares the standard deviation of log GDP per capita for:

- The six selected countries.
- All 141 countries in the balanced panel.

A higher standard deviation indicates greater dispersion in income levels within the group.

### Standard Deviation Results

| Year | Six Selected Countries | All 141 Countries |
|---|---:|---:|
| 1950 | 0.4989 | 0.9343 |
| 2022 | 1.1369 | 1.2659 |

### Change in Dispersion

| Group | 1950 | 2022 | Change |
|---|---:|---:|---:|
| Six Selected Countries | 0.4989 | 1.1369 | +0.6380 |
| All 141 Countries | 0.9343 | 1.2659 | +0.3316 |

## Interpretation

The six selected countries experienced increasing income dispersion between 1950 and 2022. Their standard deviation of log GDP per capita rose from 0.4989 to 1.1369, while the corresponding figure for all 141 countries increased from 0.9343 to 1.2659. The increase was larger among the six selected countries, suggesting that their economic growth paths became more divergent over time. The doubling-year analysis also reveals substantial differences in growth timing: Malta doubled its 1950 GDP per capita in 1968, while Malawi did so in 2009. Malaysia reached this milestone in 1978. However, the six-country group is a small and specifically selected sample, so its pattern should not be treated as representative of all countries. Differences in historical conditions and economic shocks may also explain the observed paths.

---

# 📌 Summary of Key Findings

| Question | Main Finding |
|---|---|
| Q1 | Changing indicators affected rankings more than changing the aggregation method. |
| Q2 | Female labour force participation and urban population were the least correlated indicators (ρ = 0.001). |
| Q3 | Malaysia recorded annualized log GDP per capita growth of 3.29% between 1950 and 2022. |
| Q4 | Malaysia doubled its 1950 GDP per capita in 1978; income dispersion increased in both country groups. |

## Key Numerical Answers

| Required Result | Answer |
|---|---:|
| Q1 — Malaysia Rank under I1 | 63 |
| Q1 — Malaysia Rank under I2 | 71 |
| Q1 — Malaysia Rank under I3 | 63 |
| Q2 — Least Correlated Pair | Female Labour Participation & Urban Population |
| Q2 — Spearman Correlation | 0.001 |
| Q3 — Base Year | 1950 |
| Q3 — Annualized Log Growth | 3.29% |
| Q4 — Malaysia Doubling Year | 1978 |
| Q4 — Six-Country SD in 1950 | 0.4989 |
| Q4 — Six-Country SD in 2022 | 1.1369 |

---

# 🛠️ How to Run the Project

## Requirements

Python 3.13 or a compatible Python version is recommended.

Required libraries:

```bash
pip install pandas numpy matplotlib seaborn scipy statsmodels
```

## Step 1 — Prepare the Data

Run the data preparation script once:

```bash
python code/00_data_prep.py
```

This downloads and prepares the original datasets and saves the processed CSV files inside `data/processed/`.

## Step 2 — Run Question 1

```bash
python code/01_q1_indices.py
```

## Step 3 — Run Question 2

```bash
python code/02_q2_analysis.py
```

## Step 4 — Run Question 3

```bash
python code/03_q3_analysis.py
```

## Step 5 — Run Question 4

```bash
python code/04_q4_analysis.py
```

The question scripts use the locally prepared datasets. They do not rerun the data preparation process.

---

# 📚 Conclusion

This assignment provides a comparative examination of economic development and long-run growth using international economic data.

The composite indices demonstrate that development rankings are influenced by the indicators included in the index as well as the aggregation method. The correlation analysis highlights relationships between economic prosperity, health, education, and other development measures, while also identifying indicators with very weak associations.

The historical analysis of Malaysia demonstrates substantial long-run growth in GDP per capita. Finally, the cross-country analysis shows that countries experienced different growth trajectories and that income dispersion increased between 1950 and 2022.

Overall, the findings demonstrate the importance of selecting appropriate indicators, statistical methods, and visualizations when studying economic development.

---

**Course:** ECO346 — Data Visualization Techniques for Economists  
**Registration Number:** FA24-BED-004  
**Section:** B  
**Assignment:** 2