import pandas as pd


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """Transform input DataFrame to required format for liquid handler."""
    output = df.copy()

    output["sample_name"] = output["sample_id"]
    output["transfer_volume"] = output["volume"].astype(float)
    output["destination"] = output["well"]

    return output[
        ["sample_name", "destination", "transfer_volume"]
    ]