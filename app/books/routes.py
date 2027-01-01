from fastapi import APIRouter, Depends, Path, Query
from app.books.schemas import Book, BookUpdate
from app.utils.db import get_db
from sqlalchemy.orm import Session
from app.books import controller

books_routes = APIRouter(prefix='/books')

# Add Books
@books_routes.post('/add_new', status_code=201)
def add_new_book(book: Book, db:Session = Depends(get_db)):
    return controller.add_book(book, db)

# View all books
@books_routes.get('/all_books', status_code=200)
def view_books(db:Session = Depends(get_db)):
    return controller.view_books(db)

# View single book
@books_routes.get('/all_books/{book_id}', status_code=200)
def get_single_book(book_id: int = Path(..., description="The id of book"), db:Session = Depends(get_db)):
    return controller.get_single_book(book_id, db)

# Delete Books
@books_routes.delete('/delete', status_code=204)
def delete_book(book_id: int = Path(..., description="The id of book"), db:Session = Depends(get_db)):
    return controller.delete_book(book_id, db)

# Update Book Info
@books_routes.patch('/edit/{book_id}', status_code=200)
def update_info(book_update: BookUpdate, book_id: int = Path(..., description="The id of book"), db:Session = Depends(get_db)):
    return controller.update_book(book_update, book_id, db)