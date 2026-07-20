from pydantic import BaseModel, Field
from enum import Enum
from typing import Annotated, Optional

class Genre(str,Enum):
    action = 'action'
    comedy = 'comedy'
    drama = 'drama'
    thriller = 'thriller'

class SortField(str, Enum):
    duration = 'duration'
    rating = 'rating'

class SortOrder(str, Enum):
    asc = 'asc'
    desc = 'desc'

class MovieCreate(BaseModel):
    movie_id: Annotated[
        int,
        Field(gt=0, description="Movie ID", examples=[101])
    ]

    title: Annotated[
        str,
        Field(min_length=1, max_length=255, description="Movie Title")
    ]

    director: Annotated[
        str,
        Field(min_length=1, max_length=200, description="Director Name")
    ]

    genre: Genre

    duration: Annotated[
        int,
        Field(gt=0, description="Movie length in minutes", examples=[148])
    ]

    rating: Annotated[
        float | int,
        Field(ge=0, le=5, description="Movie rating", examples=[4.8])
    ]



class MovieUpdate(BaseModel):
    title: Annotated[
        Optional[str],
        Field(min_length=1, max_length=255, description="Movie Title")
    ] = None

    director: Annotated[
        Optional[str],
        Field(min_length=1, max_length=200, description="Director Name")
    ] = None

    genre: Optional[Genre] = None

    duration: Annotated[
        Optional[int],
        Field(gt=0, description="Movie length in minutes")
    ] = None

    rating: Annotated[
        Optional[float | int],
        Field(ge=0, le=5, description="Movie rating")
    ] = None

