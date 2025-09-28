from typing import Annotated
from pydantic import BaseModel, Field

class MovieRequest(BaseModel):
    movie: Annotated[
        str,
        Field(
            ...,
            title="Movie Title",
            description="The title of the movie for which recommendations are requested",
            example=["Superman", "Batman"]
        )
    ]
