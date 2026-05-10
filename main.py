from typing import List

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()


class Book(BaseModel):
    id: int
    title: str
    author: str
    publisher: str
    published_date: str
    page_count: int
    language: str


class BookUpdateModel(BaseModel):
    id: int
    title: str
    author: str
    publisher: str
    published_date: str
    page_count: int
    language: str


dummy_books = [
    {
        "id": 1,
        "title": "The Silent Echo",
        "author": "Evelyn Reed",
        "publisher": "Nova Press",
        "published_date": "2021-04-15",
        "page_count": 342,
        "language": "English",
    },
    {
        "id": 2,
        "title": "Quantum Dreams",
        "author": "Marcus Vance",
        "publisher": "TechTome Publishing",
        "published_date": "2023-09-02",
        "page_count": 410,
        "language": "English",
    },
    {
        "id": 3,
        "title": "L'Ombre du Vent",
        "author": "Claire Dupont",
        "publisher": "Éditions Soleil",
        "published_date": "2019-11-20",
        "page_count": 280,
        "language": "French",
    },
    {
        "id": 4,
        "title": "Data Structures in Python",
        "author": "Alan Turing Jr.",
        "publisher": "CodeHouse",
        "published_date": "2020-01-10",
        "page_count": 550,
        "language": "English",
    },
    {
        "id": 5,
        "title": "El Jardín Secreto",
        "author": "Mateo Silva",
        "publisher": "Libros del Sur",
        "published_date": "2022-06-30",
        "page_count": 315,
        "language": "Spanish",
    },
    {
        "id": 6,
        "title": "Beyond the Horizon",
        "author": "Sarah Jenkins",
        "publisher": "Voyager Books",
        "published_date": "2018-03-12",
        "page_count": 425,
        "language": "English",
    },
    {
        "id": 7,
        "title": "Der rote Vogel",
        "author": "Hans Müller",
        "publisher": "Berliner Verlag",
        "published_date": "2021-12-05",
        "page_count": 210,
        "language": "German",
    },
    {
        "id": 8,
        "title": "Culinary Alchemy",
        "author": "Chef Juliette",
        "publisher": "Gourmet Reads",
        "published_date": "2023-01-15",
        "page_count": 198,
        "language": "English",
    },
    {
        "id": 9,
        "title": "The Martian Blueprint",
        "author": "David Chen",
        "publisher": "Sci-Fi Central",
        "published_date": "2024-02-28",
        "page_count": 380,
        "language": "English",
    },
    {
        "id": 10,
        "title": "Sztuka Przetrwania",
        "author": "Anna Kowalska",
        "publisher": "Wydawnictwo Znak",
        "published_date": "2020-08-18",
        "page_count": 290,
        "language": "Polish",
    },
]


@app.get("/api-health")
def api_check():
    return {"message": "Api is working fine"}


@app.get("/books", response_model=List[Book])
async def get_all_books():
    return dummy_books


@app.post("/create-book", status_code=status.HTTP_201_CREATED)
async def create_a_book(book_data: Book) -> dict:
    new_book = book_data.model_dump()
    dummy_books.append(new_book)
    return new_book


@app.get("/book/{book_id}")
async def get_single_book(book_id: int) -> dict:
    for book in dummy_books:
        if book["id"] == book_id:
            return book

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book Not Found")


@app.patch("/book/{book_id}")
async def update_book(book_id: int, book_update_data: BookUpdateModel) -> dict:
    for book in dummy_books:
        if book["id"] == book_id:
            book["title"] = book_update_data.title
            book["author"] = book_update_data.author
            book["publisher"] = book_update_data.publisher
            book["published_date"] = book_update_data.published_date
            book["page_count"] = book_update_data.page_count
            book["language"] = book_update_data.language

            return book

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book Not Found")


@app.get("/book/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int) -> dict:
    for book in dummy_books:
        if book["id"] == book_id:
            dummy_books.remove(book)

            return {}

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book Not Found")
