from bson import ObjectId
from app.database import books_collection

async def get_all_books():
    books = await books_collection.find().to_list(100)
    for book in books:
        book["id"] = str(book["_id"])
        del book["_id"]
    return books

async def get_book(book_id: str):
    book = await books_collection.find_one({"_id": ObjectId(book_id)})
    if not book:
        return None
    book["id"] = str(book["_id"])
    del book["_id"]
    return book

async def create_book(data: dict):
    result = await books_collection.insert_one(data)
    return str(result.inserted_id)

async def delete_book(book_id: str):
    result = await books_collection.delete_one({"_id": ObjectId(book_id)})
    return result.deleted_count
