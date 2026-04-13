import argparse

from parser import load_csv
from validator import validate_all, validate_rows
from transformer import transform
from reporter import generate_summary, print_summary, log_summary
from logger_config import setup_logger
from exporter import export_json


def main():

    parser = argparse.ArgumentParser(
        description="Workflow CSV transformation tool"
    )

    parser.add_argument(
        "input_file",
        help="Path to input CSV file"
    )

    parser.add_argument(
        "output_file",
        help="Path to output CSV file"
    )

    parser.add_argument(
        "--log-level",
        default="INFO",
        help="Logging level (DEBUG, INFO, WARNING, ERROR)"
    )

    parser.add_argument(
        "--export-json",
        action="store_true",
        help="Export transformed data as JSON file"
    )

    args = parser.parse_args()

    logger = setup_logger(args.log_level)

    try:
        logger.info(f"Loading file: {args.input_file}")

        df = load_csv(args.input_file)

        logger.info("Validating data")
        validate_all(df)
        if not validate_rows(df):
            print("WARNING:Validation errors found - see logs/validation_errors.json for details")
            logger.warning("Validation errors found - see logs/validation_errors.json for details")

        logger.info("Transforming data")
        output_df = transform(df)

        if args.export_json:
            json_path = args.output_file.replace(".csv", ".json")
            logger.info(f"Exporting JSON: {json_path}")
            export_json(output_df, json_path)
        else:
            logger.info(f"Saving output: {args.output_file}")
            output_df.to_csv(args.output_file, index=False)

        summary = generate_summary(df)
        print_summary(summary)
        log_summary(summary, logger)

        logger.info("Process completed successfully")

    except Exception as e:
        logger.error(f"Error: {e}")
        print(f"ERROR: {e}")


if __name__ == "__main__":
    main()