import math

from app.books.schemas import Book, BookUpdate
from app.books.models import BooksModel
from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.users.models import UserModel

def add_book(book: Book, db: Session, current_user: UserModel):
    existing = db.query(BooksModel).filter(
        BooksModel.isbn == book.isbn
    ).first()

    if existing:
        # Increase existing book's copies
        existing.total_copies += book.total_copies

        existing.last_updated_by = current_user.user_id

        db.commit()
        db.refresh(existing)

        return existing, False

    data = book.model_dump()
    data["created_by"] = current_user.user_id

    new_book = BooksModel(**data)
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book, True

SORT_FIELDS = [
    "book_id",
    "book_title",
    "book_author",
    "total_copies",
    "book_genre"
]

SORT_ORDER = ["ascending", "descending"]

def view_books(page, limit, sort_by, order, db):

    if sort_by not in SORT_FIELDS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid sorting field"
        )

    if order not in SORT_ORDER:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid sorting order"
        )
    
    sort_column = getattr(BooksModel, sort_by)

    if order == "ascending":
        sort_column = sort_column.asc()
    else:
        sort_column = sort_column.desc()

    offset = (page-1)*limit

    books = (
        db.query(BooksModel)
        .order_by(sort_column)
        .offset(offset)
        .limit(limit)
        .all()
    )

    if not books:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="There's nothing here"
        )

    total_books = db.query(BooksModel).count()
    total_pages = math.ceil(total_books / limit)
    
    return {
        "page": page,
        "limit": limit,
        "total_books": total_books,
        "total_pages": total_pages,
        "books": books
    }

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
def update_book(book_update: BookUpdate, book_id, db:Session, current_user: UserModel):
    existing = db.get(BooksModel, book_id)
    if not existing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No book with id {book_id} found"
        )

    updated = book_update.model_dump(exclude_unset=True)
    for field, value in updated.items():
        setattr(existing, field, value)
    existing.last_updated_by = current_user.user_id

    db.commit()
    db.refresh(existing)

    return existing