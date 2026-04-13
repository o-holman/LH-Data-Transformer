import pandas as pd

"""generate and print summary statistics about the workflow"""

def generate_summary(df: pd.DataFrame) -> dict:
    """Generate summary statistics from the input DataFrame."""
    return {
        "rows_processed": len(df),
        "unique_samples": df["sample_id"].nunique(),
        "total_volume": float(df["volume"].sum())
    }


def print_summary(summary: dict) -> None:
    """Print summary statistics to the console."""
    print("\nWorkflow Summary")
    print("----------------")
    print(f"Rows processed: {summary['rows_processed']}")
    print(f"Unique samples: {summary['unique_samples']}")
    print(f"Total volume: {summary['total_volume']} uL")


def log_summary(summary: dict, logger) -> None:
    """Log summary statistics to the configured logger."""
    logger.info("Workflow Summary")
    logger.info("Rows processed: %s", summary["rows_processed"])
    logger.info("Unique samples: %s", summary["unique_samples"])
    logger.info("Total volume: %s uL", summary["total_volume"])