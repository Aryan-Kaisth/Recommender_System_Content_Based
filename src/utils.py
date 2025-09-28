import os, sys
import json
import pandas as pd
from typing import List
from src.logger import logging
from src.exception import CustomException
import requests

def clean_feature(obj: pd.Series) -> pd.Series:
    """
    Extracts the 'name' values from a JSON-formatted string representing a list of dictionaries.
    Removes spaces from each word.

    Parameters
    ----------
    feature : str
        A JSON-formatted string representing a list of dictionaries.

    Returns
    -------
    List[str]
        List of names with spaces removed.
    """
    result = []
    try:
        data = json.loads(obj)
        for i in data:
            if "name" in i:
                result.append(i["name"])
        return [word.replace(" ", "") for word in result]
    except Exception as e:
        logging.error("Some error occured in clean_feature function")
        raise CustomException(e, sys)
    
def clean_crew(obj: pd.Series) -> pd.Series:
    """
    Extracts the names of directors, producers, and writers from a JSON-formatted string
    representing a list of crew members. Avoids duplicates if the same person has multiple roles.

    Parameters
    ----------
    obj : str
        A JSON string representing a list of dictionaries with keys like 'job' and 'name'.

    Returns
    -------
    List[str]
        A list of unique names who are directors, producers, or writers.
    """
    roles_of_interest = {"Director", "Producer", "Writer"}
    result = set()  # use set to avoid duplicates
    try:
        data = json.loads(obj)
        for person in data:
            name = person.get("name")
            if name and person.get("job") in roles_of_interest:
                result.add(name)
        return [name.replace(" ", "") for name in result]

    except Exception as e:
        logging.error("Some error occured in clean_crew function")
        raise CustomException(e, sys)


import requests
from src.logger import logging
from src.exception import CustomException
import sys

OMDB_API_KEY = "9fe836a5"  # Your OMDb API key

def fetch_poster(movie_title: str) -> str:
    """
    Fetch movie poster URL from OMDb API using movie title.
    Returns a fallback image if poster is not available or API fails.
    Uses logging and CustomException for error handling.
    """
    url = f"http://www.omdbapi.com/?t={movie_title}&apikey={OMDB_API_KEY}"

    try:
        logging.info(f"Fetching poster for movie: {movie_title}")
        response = requests.get(url, timeout=5)  # prevent hanging
        response.raise_for_status()
        data = response.json()

        poster_url = data.get("Poster")
        if poster_url and poster_url != "N/A":
            logging.info(f"Poster fetched successfully for '{movie_title}'")
            return poster_url
        else:
            logging.warning(f"No poster found for '{movie_title}', using fallback image")
            return "https://via.placeholder.com/500x750?text=No+Image"

    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching poster for '{movie_title}': {e}")
        # Raise your custom exception if needed
        raise CustomException(e, sys)
        # Or return fallback if you want pipeline to continue:
        # return "https://via.placeholder.com/500x750?text=No+Image"
