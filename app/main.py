from fastapi import FastAPI, Request, HTTPException, Form, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from src.pipelines.recommendation_pipeline import RecommendationPipeline
from src.logger import logging
from src.exception import CustomException
from app.schemas import MovieRequest

app = FastAPI(title="Content Based Recommender System")

# Mount static folder
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates folder
templates = Jinja2Templates(directory="templates")

# Initialize recommender
recommender = RecommendationPipeline()
movies = recommender.data["title"].tolist()  # for dropdown

# Dependency to convert Form data into Pydantic model
def get_movie_request(movie: str = Form(...)) -> MovieRequest:
    return MovieRequest(movie=movie)

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "movies": movies}
    )

@app.post("/recommend", response_class=HTMLResponse)
async def recommend(
    request: Request, 
    movie_request: MovieRequest = Depends(get_movie_request)  # use Pydantic model
):
    try:
        movie = movie_request.movie
        logging.info(f"Received movie for recommendation: {movie}")

        if movie not in movies:
            logging.warning(f"Movie '{movie}' not found in dataset")
            raise HTTPException(
                status_code=404,
                detail=f"Movie '{movie}' does not exist in the dataset"
            )

        recommendations = recommender.recommend(movie)
        logging.info(f"Recommendations for '{movie}': {[m['title'] for m in recommendations]}")

        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "movies": movies,
                "selected_movie": movie,
                "recommendations": recommendations
            }
        )

    except CustomException as e:
        logging.error(f"Recommendation failed: {e}")
        raise HTTPException(
            status_code=500,
            detail="Recommendation failed! Please enter a valid movie"
        )