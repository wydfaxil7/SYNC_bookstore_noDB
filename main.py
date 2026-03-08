from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

books = {
    1: "Atomic Habit",
    2: "Pablo Escobar",
    3: "Clean Code",
    4: "The subtle art of not giving a fuck"
}

class Book(BaseModel):
    id: int
    name: str

class BookResponse(BaseModel):
    id: int
    name: str

class BookUpdate(BaseModel):
    name: str

@app.get("/")
async def root():
    return {"message": "Hello World, BRUH!"}

@app.get("/books/{book_id}", response_model = BookResponse)
async def get_book(book_id: int):
    if book_id in books:
        return BookResponse(id =book_id, name = books[book_id])
    
    return {"error": "book not found"} # get single book


@app.post("/books", response_model=BookResponse)
async def add_book(book: Book):
    books[book.id] = book.name
    return book #add book

@app.get("/books", response_model=List[BookResponse])
async def get_books():
    return [BookResponse(id=k, name=v) for k, v in books.items()] #get all books

@app.delete("/books/{book_id}")
async def delete_book(book_id: int):
    if book_id in books:
        deleted_book = books.pop(book_id)
        return {"message": f"{deleted_book} deleted successfully"}
    
    return {"error": "ERROR WHILE DELETING"} # Deletes a book

@app.put("/books/{book_id}", response_model=BookResponse)
async def update_book(book_id: int, book: BookUpdate):
    if book_id in books:
        books[book_id] = book.name
        return BookResponse(id=book_id, name=book.name)
    
    return{"error": "Book cannot be updated"}