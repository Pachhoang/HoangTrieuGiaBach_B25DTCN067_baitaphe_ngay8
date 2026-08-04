from sqlalchemy.orm import Session
import models
import schemas


def create_book(db: Session, book: schemas.BookCreate):
    new_book = models.BookModel(**book.model_dump())

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book


def get_books(db: Session):
    return db.query(models.BookModel).all()