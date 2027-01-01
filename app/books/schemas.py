from pydantic import BaseModel, Field, field_validator
from typing import Literal


class Book(BaseModel):
    book_title: str = Field(..., max_length=50)
    book_author: str = Field(..., max_length=50)
    isbn: str = Field(..., max_length=50)
    total_copies: int = Field(...)
    book_genre: Literal[
    # Fiction
    "literary fiction", "historical fiction", "science fiction", "fantasy",
    "dystopian", "mystery", "thriller", "crime", "horror", "romance",
    "adventure", "western", "magical realism", "humor", "satire",
    "short stories", "graphic novel",
    # Non-fiction
    "biography", "autobiography", "memoir", "history", "true crime",
    "science", "technology", "philosophy", "psychology", "self-help",
    "business", "economics", "politics", "religion", "spirituality",
    "travel", "cooking", "health", "art", "education", "essays",
    "journalism",
    # Form or audience
    "poetry", "drama", "children's", "young adult",
]
    
    @field_validator("isbn")
    @classmethod
    def clean_isbn(cls, value: str) -> str:
        value = value.replace("-", "").replace(" ", "").upper()
        is_isbn10 = len(value) == 10 and value[:9].isdigit() and (value[9].isdigit() or value[9] == "X")
        is_isbn13 = len(value) == 13 and value.isdigit()
        if not (is_isbn10 or is_isbn13):
            raise ValueError("ISBN must be a valid 10 or 13 character ISBN")
        return value


class BookUpdate(BaseModel):
    book_title: str | None = Field(default=None, max_length=50)
    book_author: str | None = Field(default=None, max_length=50)
    isbn: str | None = Field(default=None, max_length=50)
    total_copies: int | None = None

    book_genre: Literal[
        # Fiction
        "literary fiction", "historical fiction", "science fiction", "fantasy",
        "dystopian", "mystery", "thriller", "crime", "horror", "romance",
        "adventure", "western", "magical realism", "humor", "satire",
        "short stories", "graphic novel",

        # Non-fiction
        "biography", "autobiography", "memoir", "history", "true crime",
        "science", "technology", "philosophy", "psychology", "self-help",
        "business", "economics", "politics", "religion", "spirituality",
        "travel", "cooking", "health", "art", "education", "essays",
        "journalism",

        # Form or audience
        "poetry", "drama", "children's", "young adult",
    ] | None = None

    @field_validator("isbn")
    @classmethod
    def clean_isbn(cls, value: str | None) -> str | None:
        if value is None:
            return value

        value = value.replace("-", "").replace(" ", "").upper()

        is_isbn10 = (
            len(value) == 10
            and value[:9].isdigit()
            and (value[9].isdigit() or value[9] == "X")
        )

        is_isbn13 = len(value) == 13 and value.isdigit()

        if not (is_isbn10 or is_isbn13):
            raise ValueError("ISBN must be a valid 10 or 13 character ISBN")

        return value
