import pandas as pd

"""export transformed data as json file"""

def export_json(df: pd.DataFrame, filepath: str):
    """
    Export DataFrame to JSON file. Return 
    """
    df.to_json(filepath, orient="records", indent=4)
