import re
import pandas as pd
import json
import time

"""validate input data for required columns, value ranges, and duplicates"""

REQUIRED_COLUMNS = [
    "sample_id",
    "source_plate",
    "destination_plate",
    "volume",
    "well"
]

CONFIG_PARAMS = json.load(open("src/config.json"))


def validate_columns(df: pd.DataFrame):
    """Check for required columns in the DataFrame."""
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")
    
def validate_rows(df: pd.DataFrame) -> bool:
    """Check for invalid rows (e.g., missing values) and collect errors."""
    failed_rows = []
    for idx, row in df.iterrows():
        errors = []
        if row.isnull().any():
            errors.append(f"Row {idx} has missing values")
        if row["volume"] <= 0:
            errors.append(f"Row {idx} has non-positive volume: {row['volume']}")
        if row["volume"] > CONFIG_PARAMS["maximum_volume"]:
            errors.append(f"Row {idx} has volume exceeding maximum: {row['volume']}")
        if not validate_well(row["well"]):
            errors.append(f"Row {idx} has invalid well: {row['well']}") 
        
        if errors:
            failed_rows.append({
                "row_index": idx,
                "errors": errors
            })

        json.dump(failed_rows, open(f"logs/{time.strftime('%Y-%m-%d-%H-%M-%S')}_validation_errors.json", "w"), indent=4)

    return failed_rows == []

def validate_well(well: str) -> bool:
    """Validate well position format (e.g., A1, B12)."""
    pattern = r"^[A-H](?:[1-9]|1[0-2])$"
    return bool(re.match(pattern, str(well)))


def validate_volumes(df: pd.DataFrame) -> None:
    """Check that volume values are within acceptable ranges."""
    if (df["volume"] <= 0).any():
        raise ValueError("Volume must be greater than zero")

    if (df["volume"] > CONFIG_PARAMS["maximum_volume"]).any():
        raise ValueError(f"Volume ({df['volume'].max()}) exceeds maximum allowed ({CONFIG_PARAMS['maximum_volume']})")


def validate_duplicates(df: pd.DataFrame) -> None:
    """Check for duplicate sample IDs."""
    duplicates = df["sample_id"].duplicated()

    if duplicates.any():
        raise ValueError(f"Duplicate sample IDs detected: {df[duplicates]['sample_id'].tolist()}")


def validate_wells(df: pd.DataFrame) -> None:
    """Check that well positions are valid."""
    invalid_wells = df[~df["well"].apply(validate_well)]

    if not invalid_wells.empty:
        raise ValueError(f"Invalid well positions detected: {invalid_wells['well'].tolist()}")

def validate_all(df: pd.DataFrame) -> None:
    """Run all validation checks on the DataFrame."""
    validate_columns(df)
    # validate_volumes(df)
    validate_duplicates(df)
    #validate_wells(df)
