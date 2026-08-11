from fastapi import FastAPI
from pydantic import BaseModel


class MessageInput(BaseModel):
    text: str
    sender: str
    language: str


class StudentRecord(BaseModel):
    name: str
    age: int
    course: str

class Library(BaseModel):
    id: str
    name: str
    author: str
    


students = {
    "1": {"name": "sylvia", "grade": "A"},
    "2": {"name": "john", "grade": "B"},
    "3": {"name": "alice", "grade": "A-"}
}

app = FastAPI()

# @app.get("/")
# def home() :
#     return {"message": "Hello Sylvia!"}

# @app.get("/greet/{name}")
# def greet(name: str):
#     return {"message": f"Hello, {name}! Welcome to your AI journey. "}


# @app.post("/message")
# def receive_message(data: MessageInput) :
#     response_text = f"You have received a message from {data.sender} in {data.language} saying '{data.text}'"

#     return {
#         "received": data.text,
#         "from": data.sender,
#         "language": data.language,
#         "status":"Message received succesfully"
#     }

# students record api

# @app.get("/")
# def student_records():
#     return{
#         "message": "Student Record API"
#     }

# @app.get("/student/{student_id}")
# def student_record(student_id: str):
#     if student_id in students:
#         return students[student_id]
#     else:
#         return {"error": "Student not found"}

# @app.post("/student")
# def student(data: StudentRecord):
#     return {
#         "name": data.name,
#         "age": data.age,
#         "course": data.course,
#         "message":" You have successfully created this student"
#     }


# a simple book list api

library = {
    "1":{"name": "Pearls", "author": "James Koinange"},
    "2":{"name": "Mastery", "author": "  Rick Grimes"},
    "3":{"name": "Power", "author": "Anne Waitheka"},
}



# fetch all books
@app.get("/")
def retrieve_books():
    return(library)

# fetch specific book
@app.get("/book/{book_id}")
def retrieve_book(book_id : str):
    if book_id in library:
        return library[book_id]
    else:
        return{"error":"There is no such book"}

# # create a book
@app.post("/book/create")
def create_book(data: Library):
    library[data.id] = {"name": data.name, "author": data.author}
    return{

        **data.model_dump(),"message": "You have successfully created a book"
    }

