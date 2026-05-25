from fastapi import FastAPI
from pydantic import BaseModel
import json
import os

app = FastAPI()

class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str

@app.get("/courses")
def get_courses():
    with open("courses.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    return data

@app.post("/courses")
def create_course(course: Course):
    with open("courses.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    data.append(course.model_dump()) 

    with open("courses.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        
    return {"message": "수강기록이 성공적으로 추가되었습니다.", "added": course}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)