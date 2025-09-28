import os, sys
import pandas as pd
from src.logger import logging
from src.exception import CustomException
from dataclasses import dataclass
from sklearn.model_selection import train_test_split

@dataclass
class DataIngestionConfig:
    raw_data_path = os.path.join("artifacts/data_ingestion", "raw.csv")

class DataIngestion:
    def __init__(self):
        self.ingestion_config = DataIngestionConfig()
    
    def initiate_data_ingestion(self):
        logging.info("Data ingestion started")
        try:
            logging.info("Reading the data from the respective source")
            credits = pd.read_csv(os.path.join("data", "tmdb_5000_credits.csv"))
            movies = pd.read_csv(os.path.join("data", "tmdb_5000_movies.csv"))

            logging.info("Data reading completed")

            logging.info("Merging the data based on title feature")
            data = pd.merge(movies, credits, on="title")

            os.makedirs(os.path.dirname(self.ingestion_config.raw_data_path), exist_ok=True)
            data.to_csv(self.ingestion_config.raw_data_path, index=False)
            logging.info("Raw data saved in artifacts")
            return self.ingestion_config.raw_data_path

        except Exception as e:
            logging.error("Error occured in data ingestion stage")
            raise CustomException(e, sys)