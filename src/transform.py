"""Data transformation pipeline."""

import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)


class DataTransformer:
    def __init__(self, rules: dict = None):
        self.rules = rules or {}

    def clean(self, df: pd.DataFrame) -> pd.DataFrame:
        initial_rows = len(df)
        df = df.drop_duplicates()
        df = df.dropna(thresh=len(df.columns) * 0.5)
        logger.info(f"Cleaned: {initial_rows} -> {len(df)} rows")
        return df

    def add_features(self, df: pd.DataFrame) -> pd.DataFrame:
        for col in df.select_dtypes(include="number").columns:
            df[f"{col}_zscore"] = (df[col] - df[col].mean()) / (df[col].std() + 1e-10)
        return df

    def run(self, df: pd.DataFrame) -> pd.DataFrame:
        df = self.clean(df)
        df = self.add_features(df)
        return df
