from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session

import crud
import models
import schemas
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post(
    "/books",
    response_model=schemas.BookResponse,
    status_code=status.HTTP_201_CREATED
)
def create_book(
    book: schemas.BookCreate,
    db: Session = Depends(get_db)
):
    return crud.create_book(db, book)


@app.get(
    "/books",
    response_model=list[schemas.BookResponse]
)
def get_books(
    db: Session = Depends(get_db)
):
    return crud.get_books(db)