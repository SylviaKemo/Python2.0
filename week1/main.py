from fastapi import FastAPI
from pydantic import BaseModel
from database import books_collection
from bson import ObjectId


class Book(BaseModel):
    name: str
    author: str
    

app = FastAPI()

# a simple book list api


# fetch all books
@app.get("/")
async def retrieve_books():
    books = await books_collection.find().to_list(100)
    for book in books:
        book["_id"] = str(book["_id"])
    return books

# fetch specific book
@app.get("/book/{book_id}")
async def retrieve_book(book_id : str):
    book = await books_collection.find_one({"_id": ObjectId(book_id)})
    if not book:
        return {"error": "There is no such book"}

    book["_id"] = str(book["_id"])
    return book

# # create a book
@app.post("/book/create")
async def create_book(data: Book):
   new_book = data.model_dump()
   result = await books_collection.insert_one(new_book)
   return {"message": "Book created successfully", "id": str(result.inserted_id)}

@app.delete("/book/{book_id}")
async def delete_book(book_id: str):
    result = await books_collection.delete_one({"_id": ObjectId("_id")})
    if result.deleted_count == 0:
        return {"error": "There is no such book"}

    return {"message": "Book successfully deleted"}