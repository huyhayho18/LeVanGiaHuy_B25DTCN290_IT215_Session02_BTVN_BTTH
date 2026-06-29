from fastapi import FastAPI
from pydantic import BaseModel, Field


courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    }
]

app = FastAPI()

@app.get("/health")
def get_health():
    return{"message": "API is running"}

@app.get("/courses")
def get_courses():
    return courses

@app.get("/courses/{course_id}")
def get_course(course_id : int):
    if course_id <= 0:
        return {"message": "lỗi id phai > 0"}

    for i in courses:
        if course_id == i["id"]:
            return i
            
    return {"message": "404"}
        
