import pandas as pd

# ==================================================
# ECO346 ASSIGNMENT 2 — DATA LOADING & PREPARATION
# ==================================================

# Dataset URLs
WDI_URL = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/wdi_multi.csv"
COUNTRIES_URL = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/countries.csv"
MPD_URL = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/mpd2023.csv"

# Assignment details
REGISTRATION = "FA24-BED-004"
SECTION = "B"
FOCUS_COUNTRY = "MYS"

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


# ==================================================
# 1. LOAD DATASETS
# ==================================================

def load_data():

    wdi = pd.read_csv(WDI_URL)
    countries = pd.read_csv(COUNTRIES_URL)
    mpd = pd.read_csv(MPD_URL)

    return wdi, countries, mpd


# ==================================================
# 2. PREPARE WDI DATA FOR Q1 AND Q2
# ==================================================

def prepare_wdi(wdi):

    # Select observations from 2019 to 2024
    recent = wdi[wdi["year"].between(2019, 2024)].copy()

    # Sort observations by year
    recent = recent.sort_values("year")

    # Select latest non-missing value for each indicator
    latest = (
        recent.groupby("iso3")
        .agg(
            country=("country", "last"),
            **{
                indicator: (indicator, "last")
                for indicator in INDICATORS
            }
        )
        .reset_index()
    )

    # Retain countries with all eight indicators
    latest = latest.dropna(subset=INDICATORS).copy()

    return latest.sort_values("country").reset_index(drop=True)


# ==================================================
# 3. VERIFY AND PREPARE DATA
# ==================================================

def main():

    print("\n" + "=" * 55)
    print("ECO346 ASSIGNMENT 2 — DATA PREPARATION")
    print("=" * 55)

    # Load datasets
    print("\n[1] Loading datasets...")

    wdi, countries, mpd = load_data()

    print("SUCCESS: All three datasets loaded.")

    # Dataset dimensions
    print("\n[2] Dataset Summary")

    print(f"WDI       : {wdi.shape[0]:,} rows, {wdi.shape[1]} columns")
    print(f"Countries : {countries.shape[0]:,} rows, {countries.shape[1]} columns")
    print(f"MPD       : {mpd.shape[0]:,} rows, {mpd.shape[1]} columns")

    # Verify indicators
    missing_indicators = [
        col for col in INDICATORS
        if col not in wdi.columns
    ]

    if missing_indicators:
        raise ValueError(f"Missing WDI indicators: {missing_indicators}")

    # Verify assigned countries
    available = set(wdi["iso3"].dropna().unique())

    missing_countries = [
        code for code in ASSIGNED_COUNTRIES
        if code not in available
    ]

    if missing_countries:
        raise ValueError(f"Missing assigned countries: {missing_countries}")

    # Prepare WDI
    print("\n[3] Preparing WDI Dataset for Q1 and Q2...")

    wdi_prepared = prepare_wdi(wdi)

    print(f"Countries retained: {len(wdi_prepared)}")
    print(f"Expected countries: 137")

    if len(wdi_prepared) != 137:
        raise ValueError("Expected 137 countries. Check WDI preparation.")

    # Verify MPD historical coverage
    mpd_historical = mpd[
        mpd["year"].between(1950, 2022)
    ]

    print("\n[4] Historical MPD Data")

    print(f"Year range       : {mpd_historical['year'].min()}–{mpd_historical['year'].max()}")
    print(f"Unique countries : {mpd_historical['countrycode'].nunique()}")

    # Final status
    print("\n" + "=" * 55)
    print("DATA PREPARATION SUCCESSFUL")
    print("=" * 55)

    print(f"Registration : {REGISTRATION}")
    print(f"Section      : {SECTION}")
    print(f"Focus Country: Malaysia ({FOCUS_COUNTRY})")

    print("\nDatasets ready:")
    print("- wdi_prepared (Q1 and Q2)")
    print("- mpd (Q3 and Q4)")
    print("- countries (country information)")

    print("=" * 55)

    return wdi_prepared, mpd, countries


# ==================================================
# 4. RUN SCRIPT
# ==================================================

if __name__ == "__main__":
    wdi_prepared, mpd, countries = main()