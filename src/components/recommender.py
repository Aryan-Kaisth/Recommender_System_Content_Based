import os
import joblib
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from dataclasses import dataclass
from src.logger import logging
from src.exception import CustomException

import os
import joblib
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from dataclasses import dataclass
from src.logger import logging
from src.exception import CustomException

@dataclass
class RecommenderConfig:
    vectors_path: str = os.path.join("artifacts", "data_transformation", "vectors.pkl")
    similarity_matrix_path: str = os.path.join("artifacts", "recommender", "similarity_matrix.pkl")

class Recommender:
    def __init__(self):
        self.config = RecommenderConfig()
        os.makedirs(os.path.dirname(self.config.similarity_matrix_path), exist_ok=True)

    def generate_similarity_matrix(self):
        try:
            # Load precomputed TF-IDF vectors
            vectors = joblib.load(self.config.vectors_path)
            logging.info("Vectors loaded successfully")

            # Compute cosine similarity
            similarity_scores = cosine_similarity(vectors)
            logging.info("Cosine similarity matrix calculated")

            # Save similarity matrix
            joblib.dump(similarity_scores, self.config.similarity_matrix_path)
            logging.info(f"Similarity matrix saved at {self.config.similarity_matrix_path}")

            return similarity_scores

        except Exception as e:
            logging.error("Error while generating similarity matrix")
            raise CustomException(e, __import__("sys"))