from fastapi import APIRouter, Depends, Path, Query, Response
from app.books.schemas import Book, BookListResponse, BookUpdate, BookResponse
from app.users.models import UserModel
from app.users.schemas import User
from app.utils.db import get_db
from app.utils.helper import is_authenticated, role_required
from sqlalchemy.orm import Session
from app.books import controller

books_routes = APIRouter(prefix='/books')

# Add Books
@books_routes.post('/add_new', response_model=BookResponse)
def add_new_book(book: Book, response: Response, db:Session = Depends(get_db), current_user: UserModel = Depends(role_required(["admin", "moderator"]))):
    result, created = controller.add_book(book, db, current_user)
    response.status_code = 201 if created else 200
    return result

# View all books
@books_routes.get('/all_books', response_model=BookListResponse)
def view_books(page: int = Query(1, ge=1), limit: int = Query(10, ge=1, le=100), sort_by: str = Query('book_id'), order: str = Query('ascending'), db:Session = Depends(get_db), user: UserModel = Depends(is_authenticated)):
    return controller.view_books(page, limit, sort_by, order, db)

# View single book
@books_routes.get('/all_books/{book_id}', response_model=BookResponse)
def get_single_book(book_id: int = Path(..., description="The id of book"), db:Session = Depends(get_db), user: UserModel = Depends(is_authenticated)):
    return controller.get_single_book(book_id, db)

# Delete Books
@books_routes.delete('/delete/{book_id}', status_code=204)
def delete_book(book_id: int = Path(..., description="The id of book"), db:Session = Depends(get_db), current_user: UserModel = Depends(role_required(["admin", "moderator"]))):
    return controller.delete_book(book_id, db)

# Update Book Info
@books_routes.patch('/edit/{book_id}', response_model=BookResponse)
def update_info(book_update: BookUpdate, book_id: int = Path(..., description="The id of book"), db:Session = Depends(get_db), current_user: UserModel = Depends(role_required(["admin", "moderator"]))):
    return controller.update_book(book_update, book_id, db, current_user)