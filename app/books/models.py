from sqlalchemy import CheckConstraint, Column, Integer, String, ForeignKey
from app.utils.db import Base

class BooksModel(Base):
    __tablename__ = "books"
    __table_args__ = (
        CheckConstraint("length(isbn) IN (10, 13)", name="ck_books_isbn_length"),
        CheckConstraint("total_copies >= 0", name="ck_books_total_copies"),
    )

    book_id = Column(Integer, primary_key=True)
    book_title = Column(String(200), nullable=False)
    book_author = Column(String(100), nullable=False)
    isbn = Column(String(13), nullable=False, unique=True)
    book_genre = Column(String(50), nullable=False)
    total_copies = Column(Integer, nullable=False, default=0)
    
    created_by = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    last_updated_by = Column(Integer, ForeignKey("users.user_id"), nullable=False)
   