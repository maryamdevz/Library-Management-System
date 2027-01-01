from fastapi import FastAPI
from app.utils.db import Base, engine
from app.books import models
from app.books.routes import books_routes
from app.users.routes import user_routes

Base.metadata.create_all(engine)

app = FastAPI()
app.include_router(books_routes)
app.include_router(user_routes)