from fastapi import FastAPI
from pydantic import BaseModel


class MessageInput(BaseModel):
    text: str
    sender: str
    language: str


class StudentRecord(BaseModel):
    name: str
    age: int
    grade: str
    course: str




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

@app.get("/")
def student_records():
    return{
        "message": "Student Record API"
    }

@app.get("/student/{student_id}")
def student_record(student_id: str):
    return {
        "name": student_id
    }

@app.post("/student")
def student(data: StudentRecord):
    return {
        "name": data.name,
        "age": data.age,
        "course": data.course,
        "message":" You have successfully created this student"
    }