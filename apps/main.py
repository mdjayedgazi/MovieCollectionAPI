from fastapi import FastAPI, Depends, HTTPException, status, Query
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from typing import Annotated

from apps.core.dependencies import get_db
from apps.core.database import Base,engine
from apps.model.movie import Movie
from apps.schemas.movies import MovieCreate, MovieUpdate, SortField, SortOrder



app = FastAPI()

Base.metadata.create_all(bind=engine)

#########################################
MOVIE_SORT_COLUMNS = {
    SortField.duration: Movie.duration,
    SortField.rating: Movie.rating,
}
##########################################

@app.get('/movies')
def view_movies(db: Annotated[Session, Depends(get_db)]):
    return db.query(Movie).all()




@app.get('/movies/sort')
def sort_movies(
        db: Annotated[Session, Depends(get_db)],
        sort_by: SortField = Query(
            default=SortField.rating,
            description='Field to sort by',
        ),
        order: SortOrder = Query(
            default=SortOrder.desc,
            description='Sorting order'
        )
):

    column = MOVIE_SORT_COLUMNS[sort_by]
    column = column.desc()\
        if order == SortOrder.desc\
        else column.asc()

    movies = db.query(Movie).order_by(column).all()

    if not movies:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Movies not found 😞",
        )

    return movies


@app.get('/movies/{movie_id}')
def view_specific_movie(db: Annotated[Session, Depends(get_db)], movie_id: int):
    specific_movie = db.query(Movie).filter(Movie.movie_id == movie_id).first()

    if specific_movie is not None:
        return specific_movie
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Movie not found 😞')


@app.post('/create_movies')
def create_movies(db: Annotated[Session, Depends(get_db)], new_movie : MovieCreate):
    # Dump New Movie in Movie table
    movie_model = Movie(**new_movie.model_dump())

    db.add(movie_model)
    db.commit()
    db.refresh(movie_model)

    return JSONResponse(
        status_code=status.HTTP_201_CREATED,
        content={
            'message' : 'Movie Created Successfully 😀'
        }
    )

@app.put('/movies/{movie_id}')
def update_movie(db: Annotated[Session, Depends(get_db)], movie_id: int, update_movies: MovieUpdate):
    movie = db.query(Movie).filter(Movie.movie_id == movie_id).first()

    if movie is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Movie not found 😞'
        )

    update_data = update_movies.model_dump(exclude_unset=True)

    for key,value in update_data.items():
        setattr(movie,key,value)

    db.commit()
    db.refresh(movie)

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={
            'message' : 'Movie updated successfully 😀'
        }
    )


@app.delete('/movies/{movie_id}')
def delete_movie(db: Annotated[Session, Depends(get_db)],movie_id: int):
    movie = db.query(Movie).filter(Movie.movie_id == movie_id).first()

    if movie is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Movie not found 😞'
        )

    db.delete(movie)

    db.commit()
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={
            'message' : 'Movie deleted successfully 😀'
        }
    )