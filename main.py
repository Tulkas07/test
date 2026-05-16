from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel
from typing_extensions import Annotated
app = FastAPI()
class Book(BaseModel):
    title: str
    author: str
    pages: int


library = {
    "Автор1": [
        Book(title="Книга1", author="Автор1", pages=150),
        Book(title="Книга2", author="Автор1", pages=200),
    ],
    "Автор2": [
        Book(title="Книга3", author="Автор2", pages=120),
        Book(title="Книга4", author="Автор2", pages=180),
    ],
}
def valldate(author: str, pages: int):
    if (not 3 <= len(author) <= 30) or (pages < 10):
        raise HTTPException(400, "No Access")
        



@app.get("/books")
def get_books():
    return library


@app.post("/add-book")
def add_books(title: str, author: Annotated[str, Query(min_length=3, max_length=30, description="Author`s names")], pages: Annotated[int, Query(ge=10, description="amount of pages")]):
    library[author] = [Book(title = title, author = author, pages = pages)]

@app.put("/update-book")
def update_book(old_title:str, old_author: str, title:str, pages: int):
    valldate(author=old_author, pages=pages)
    books_author = [book for book in library[old_author]]
    for book in books_author:
        if old_title == book.title:
            book.title = title
            book.pages = pages

            break

        else:
            raise HTTPException(404, "No book")
        
@app.delete("/delete-book")
def delete_book(title: str, author: str):
    for book in library[author]:
        if title == book.title:
            library[author].remove(book)

            break
        else:
            raise HTTPException(404, "No book")