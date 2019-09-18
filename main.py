"""Data pipeline orchestration."""

import logging
from src.extract import DataExtractor
from src.transform import DataTransformer

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(message)s")
logger = logging.getLogger(__name__)


def run_pipeline(config: dict):
    logger.info("Starting data pipeline...")
    extractor = DataExtractor(config)
    df = extractor.extract()

    transformer = DataTransformer()
    df = transformer.run(df)

    output_path = config.get("output", "data/processed.csv")
    df.to_csv(output_path, index=False)
    logger.info(f"Pipeline complete. Output: {output_path} ({len(df)} rows)")
    return df


if __name__ == "__main__":
    config = {"filepath": "data/raw.csv", "output": "data/processed.csv"}
    run_pipeline(config)
