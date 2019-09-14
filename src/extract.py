"""Data extraction from web."""

import pandas as pd
import logging

logger = logging.getLogger(__name__)


class DataExtractor:
    def __init__(self, source_config: dict):
        self.config = source_config

    def extract(self) -> pd.DataFrame:
        logger.info("Extracting data from web...")
        filepath = self.config.get("filepath", "data/raw.csv")
        df = pd.read_csv(filepath)
        logger.info(f"Extracted {len(df)} records")
        return df
