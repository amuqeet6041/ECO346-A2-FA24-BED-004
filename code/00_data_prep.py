import pandas as pd
from pathlib import Path


# --------------------------------------------------
# SETTINGS
# --------------------------------------------------

WDI_URL = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/wdi_multi.csv"
COUNTRIES_URL = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/countries.csv"
MPD_URL = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/mpd2023.csv"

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

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "data" / "processed"


# --------------------------------------------------
# LOAD ORIGINAL DATASETS
# --------------------------------------------------

def load_data():

    wdi = pd.read_csv(WDI_URL)
    countries = pd.read_csv(COUNTRIES_URL)
    mpd = pd.read_csv(MPD_URL)

    return wdi, countries, mpd


# --------------------------------------------------
# PREPARE WDI DATA
# --------------------------------------------------

def prepare_wdi(wdi):

    # Keep observations from 2019 to 2024
    recent = wdi[wdi["year"].between(2019, 2024)].copy()

    # Sort by year so the latest available value is selected
    recent = recent.sort_values("year")

    # Select the latest non-missing observation
    # separately for each indicator and country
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
    latest = latest.dropna(subset=INDICATORS)

    return latest.sort_values("country").reset_index(drop=True)


# --------------------------------------------------
# MAIN DATA PREPARATION
# --------------------------------------------------

def main():

    print("\n" + "=" * 55)
    print("ECO346 ASSIGNMENT 2 - DATA PREPARATION")
    print("=" * 55)

    # Load datasets
    print("\nDownloading original datasets...")

    wdi, countries, mpd = load_data()

    print("Datasets downloaded successfully.")

    # Validate WDI columns
    required_columns = ["iso3", "country", "year"] + INDICATORS

    missing_columns = [
        column for column in required_columns
        if column not in wdi.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing WDI columns: {missing_columns}"
        )

    # Validate assigned countries
    available_countries = set(wdi["iso3"].dropna().unique())

    missing_countries = [
        code for code in ASSIGNED_COUNTRIES
        if code not in available_countries
    ]

    if missing_countries:
        raise ValueError(
            f"Assigned countries not found: {missing_countries}"
        )

    # Prepare WDI cross-section
    print("\nPreparing WDI cross-section...")

    wdi_prepared = prepare_wdi(wdi)

    # Validate expected number of countries
    if len(wdi_prepared) != 137:
        raise ValueError(
            f"Expected 137 countries, found {len(wdi_prepared)}"
        )

    # Prepare output folder
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Save prepared datasets
    wdi_prepared.to_csv(
        OUTPUT_DIR / "wdi_prepared.csv",
        index=False
    )

    mpd.to_csv(
        OUTPUT_DIR / "mpd.csv",
        index=False
    )

    countries.to_csv(
        OUTPUT_DIR / "countries.csv",
        index=False
    )

    # Final report
    print("\n" + "=" * 55)
    print("DATA PREPARATION SUCCESSFUL")
    print("=" * 55)

    print(f"WDI original observations : {len(wdi):,}")
    print(f"Countries retained        : {len(wdi_prepared)}")
    print(f"Expected countries        : 137")

    print(f"\nMPD observations          : {len(mpd):,}")
    print(
        f"MPD year range            : "
        f"{mpd['year'].min()}–{mpd['year'].max()}"
    )

    print(
        f"MPD unique countries      : "
        f"{mpd['countrycode'].nunique()}"
    )

    print(f"\nRegistration              : {REGISTRATION}")
    print(f"Section                   : {SECTION}")
    print(f"Focus country             : Malaysia ({FOCUS_COUNTRY})")

    print(f"\nPrepared files saved in:\n{OUTPUT_DIR}")

    print("\nFiles created:")
    print("1. wdi_prepared.csv")
    print("2. mpd.csv")
    print("3. countries.csv")

    print("\n" + "=" * 55)


# Run only when this file is executed directly
if __name__ == "__main__":
    main()