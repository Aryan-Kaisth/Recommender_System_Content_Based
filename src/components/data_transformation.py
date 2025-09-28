import os, sys
import pandas as pd
import string
import joblib
import nltk
from dataclasses import dataclass
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from src.logger import logging
from src.exception import CustomException
from src.utils import clean_feature, clean_crew
from typing import Any
from src.components.data_ingestion import DataIngestion
@dataclass
class DataTransformationConfig:
    preprocessor_obj_file_path: str = os.path.join("artifacts", "data_transformation", "vectors.pkl")

class DataTransformation:
    def __init__(self):
        self.config = DataTransformationConfig()
        self.stop_words = set(stopwords.words("english"))
        self.lemma = WordNetLemmatizer()
        os.makedirs(os.path.dirname(self.config.preprocessor_obj_file_path), exist_ok=True)

    def prepare_tags(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Creates a clean 'tags' column by:
        - Selecting relevant features
        - Cleaning structured JSON-like columns (genres, keywords, cast, crew)
        - Splitting overview into tokens
        - Removing stopwords & punctuation, applying lemmatization
        - Joining into a single text string
        """
        try:
            logging.info("Preparing tags started")

            # Select only relevant columns
            features_selected = ["id", "title", "overview", "genres", "keywords", "cast", "crew"]
            data = data[features_selected].copy()

            # Apply cleaning functions to json-like fields
            feature_cleaning_map = {
                "genres": clean_feature,
                "keywords": clean_feature,
                "cast": clean_feature,
                "crew": clean_crew
            }
            for col, func in feature_cleaning_map.items():
                data[col] = data[col].apply(func)

            # Convert overview into tokens
            data["overview"] = data["overview"].apply(lambda x: x.lower().split() if isinstance(x, str) else [])

            # Merge into 'tags'
            data["tags"] = (
                data["genres"] + data["keywords"] + data["cast"] + data["crew"] + data["overview"]
            )

            # Final preprocessing: stopword removal, punctuation removal, lemmatization
            def clean_tokens(tokens):
                return [
                    self.lemma.lemmatize(w)
                    for w in tokens
                    if w.lower() not in self.stop_words and w not in string.punctuation
                ]

            data["tags"] = data["tags"].apply(lambda tokens: " ".join(clean_tokens(tokens)))

            # Keep only id, title, tags
            data = data[["id", "title", "tags"]]

            logging.info("Tags prepared successfully")
            return data

        except Exception as e:
            logging.error("Error in preparing tags")
            raise CustomException(e, sys)


    def initiate_data_transformation(self, data: str) -> tuple[pd.DataFrame, Any]:
        """
        Runs the full data transformation pipeline:
        - Reads the dataset
        - Prepares clean 'tags' column
        - Applies TF-IDF vectorization
        - Saves the vectorizer for later use
        Returns: (processed dataframe, tf-idf vectors)
        """
        try:
            logging.info("Reading the dataset")
            data = pd.read_csv(data)

            # Prepare tags in one step
            data = self.prepare_tags(data)
            logging.info("Tags preparation completed")

            # TF-IDF vectorization
            logging.info("Initialising a tf-idf vectorizer")
            vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1,2), stop_words="english")
            vectors = vectorizer.fit_transform(data["tags"])
            logging.info("Successfully converted the text into tf-idf vectors")

            # Save the vectorizer
            joblib.dump(vectors, self.config.preprocessor_obj_file_path)
            logging.info(f"Vectorizer saved at {self.config.preprocessor_obj_file_path}")

            return data

        except Exception as e:
            logging.error("Error in initiate_data_transformation")
            raise CustomException(e, sys)