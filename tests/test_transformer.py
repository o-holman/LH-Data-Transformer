import pandas as pd
from src.transformer import transform


def test_transform():
    df = pd.DataFrame({
        "sample_id": ["DNA001"],
        "source_plate": ["Plate_A"],
        "destination_plate": ["Plate_B"],
        "volume": [50],
        "well": ["A1"]
    })

    output = transform(df)

    assert output.iloc[0]["sample_name"] == "DNA001"
    assert output.iloc[0]["destination"] == "A1"
    assert output.iloc[0]["transfer_volume"] == 50.0