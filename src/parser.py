import pandas as pd


def load_csv(filepath: str) -> pd.DataFrame:
    """
    Load CSV file into pandas DataFrame.
    """
    return pd.read_csv(filepath)