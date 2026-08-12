from pydantic import BaseModel

class Book(BaseModel):
    name:str
    author:str


class BookResponse(BaseModel):
    id:str
    name:str
    author:str