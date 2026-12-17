from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field

app = FastAPI(title="Book API")

BOOKS = [
    {"id": 1, "title": "Dune", "author": "Frank Herbert", "year": 1965, "read": False},
    {"id": 2, "title": "Neuromancer", "author": "William Gibson", "year": 1984, "read": True},
    {"id": 3, "title": "Snow Crash", "author": "Neal Stephenson", "year": 1992, "read": True},
]


class BookCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=200)
    year: int | None = Field(default=None, ge=1, le=2100)


class Book(BookCreate):
    id: int
    read: bool = False


class BookUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    author: str | None = Field(default=None, min_length=1, max_length=200)
    year: int | None = Field(default=None, ge=1, le=2100)
    read: bool | None = None


def find_book(book_id: int):
    for book in BOOKS:
        if book["id"] == book_id:
            return book
    return None



@app.get("/")
def root():
    return {"message": "Book API"}


@app.get("/health")
def health():
    return {"status": "ok"}



@app.get("/stats")
def get_stats():
    total = len(BOOKS)
    read_count = 0
    for book in BOOKS:
        if book["read"]:
            read_count += 1
    return {
        "total": total,
        "read": read_count,
        "unread": total - read_count,
    }


@app.get("/about")
def about():
    return {"author": "Morosan Adrian", "project": "Book API"}


@app.get("/books", response_model=list[Book])
def list_books(
    author: str | None = None,
    q: str | None = None,
    read: bool | None = None,
    limit: int = 50,
):
    results = []
    for book in BOOKS:
        if author is not None and author.casefold() not in book["author"].casefold():
            continue
        if q is not None:
            query = q.casefold()
            if query not in book["title"].casefold() and query not in book["author"].casefold():
                continue
        if read is not None and book["read"] != read:
            continue
        results.append(book)

    return results[:limit]


@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    book = find_book(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book



@app.post("/books", response_model=Book, status_code=201)
def create_book(payload: BookCreate, response: Response):
    next_id = 1
    for book in BOOKS:
        if book["id"] >= next_id:
            next_id = book["id"] + 1

    new_book = {
        "id": next_id,
        "title": payload.title,
        "author": payload.author,
        "year": payload.year,
        "read": False,
    }
    BOOKS.append(new_book)
    response.headers["Location"] = f"/books/{next_id}"
    return new_book



@app.patch("/books/{book_id}", response_model=Book)
def update_book(book_id: int, payload: BookUpdate):
    book = find_book(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")

    changes = payload.model_dump(exclude_unset=True)
    if not changes:
        raise HTTPException(status_code=400, detail="No fields to update")

    for key, value in changes.items():
        book[key] = value

    return book


@app.delete("/books/{book_id}", status_code=204)
def delete_book(book_id: int):
    for i, book in enumerate(BOOKS):
        if book["id"] == book_id:
            BOOKS.pop(i)
            return Response(status_code=204)
    raise HTTPException(status_code=404, detail="Book not found")
