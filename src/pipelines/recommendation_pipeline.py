import os, sys
import joblib
import pandas as pd
from src.logger import logging
from src.exception import CustomException
from src.components.data_ingestion import DataIngestion
from src.utils import fetch_poster

class RecommendationPipeline:
    def __init__(self):
        try:
            # Load similarity matrix once
            similarity_matrix_path = os.path.join("artifacts", "recommender", "similarity_matrix.pkl")
            self.similarity_matrix = joblib.load(similarity_matrix_path)
            logging.info("Similarity matrix loaded successfully")

            # Use DataIngestion to get CSV path
            data_ingestor = DataIngestion()
            raw_data_path = data_ingestor.initiate_data_ingestion()  # returns path to CSV
            self.data = pd.read_csv(raw_data_path)
            logging.info(f"Movie data loaded successfully from {raw_data_path}")

        except Exception as e:
            logging.error("Failed to initialize RecommendationPipeline")
            raise CustomException(e, sys)

    def recommend(self, movie: str, top_n: int = 5):
        try:
            if movie not in self.data["title"].values:
                logging.error(f"Movie '{movie}' not found in dataset")
                return []

            # Get index of the movie
            movie_index = self.data[self.data["title"] == movie].index[0]

            # Get similarity scores
            scores = self.similarity_matrix[movie_index]

            # Get top N similar movies (skip the movie itself)
            top_indices = sorted(list(enumerate(scores)), key=lambda x: x[1], reverse=True)[1:top_n+1]

            # Prepare recommended movies with posters
            recommended_movies = []
            for i in top_indices:
                title = self.data.iloc[i[0]].title
                poster_url = fetch_poster(title)  # use OMDb API by title
                recommended_movies.append({
                    "title": title,
                    "poster_url": poster_url
                })

            logging.info(f"Top {top_n} recommendations for '{movie}': {[m['title'] for m in recommended_movies]}")
            return recommended_movies

        except Exception as e:
            logging.error("Recommendation failed")
            raise CustomException(e, sys)


if __name__ == "__main__":
    obj = RecommendationPipeline()
    recommendations = obj.recommend("Batman")
    print(f"Recommended movies for 'Avatar': {recommendations}")


