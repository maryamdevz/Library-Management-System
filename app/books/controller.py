from app.books.schemas import Book, BookUpdate
from app.books.models import BooksModel
from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

def add_book(book: Book, db: Session):
    existing = db.query(BooksModel).filter(
        BooksModel.isbn == book.isbn
    ).first()

    if existing:
        # Increase existing book's copies
        existing.total_copies += book.total_copies

        db.commit()
        db.refresh(existing)

        return existing

    data = book.model_dump()
    data["book_title"] = data["book_title"].strip().lower()
    data["book_author"] = data["book_author"].strip().lower()

    new_book = BooksModel(**data)
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

def view_books(db):
    books = db.query(BooksModel).all()
    if not books:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="There's nothing here"
        )
    return books

def get_single_book(book_id, db):
    book = db.query(BooksModel).get(book_id)

    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No book with id {book_id} found"
        )
    
    return book

def delete_book(book_id, db):
    book = db.query(BooksModel).get(book_id)
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No book with id {book_id} found"
        )
    db.delete(book)
    db.commit()

    return None

# Update 
def update_book(book_update: BookUpdate, book_id, db):
    existing = db.get(BooksModel, book_id)
    if not existing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No book with id {book_id} found"
        )

    updated = book_update.model_dump(exclude_unset=True)
    for field, value in updated.items():
        setattr(existing, field, value)

    db.commit()
    db.refresh(existing)

    return existing