from fastapi import APIRouter, HTTPException
from app.schemas.book import Book, BookResponse
from app.services import book_service

router = APIRouter()

@router.get("/", response_model=list[BookResponse])
async def retrieve_books():
    return await book_service.get_all_books()

@router.get("/{book_id}", response_model=BookResponse)
async def retrieve_book(book_id: str):
    book = await book_service.get_book(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.post("/create")
async def create_book(data: Book):
    book_id = await book_service.create_book(data.model_dump())
    return {"message": "Book created successfully", "id": book_id}

@router.delete("/{book_id}")
async def delete_book(book_id: str):
    deleted = await book_service.delete_book(book_id)
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message", "Book deleted successfully"}