from fastapi import FastAPI
import json
import os
from schemas import Student

app=FastAPI()
FILE_NAME="students.json"
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME,"w") as f:
        json.dump([],f)

@app.post("/students/")
def create_student(student:Student):
    with open(FILE_NAME,"r") as f:
        data=json.load(f)

    data.append(student.dict())

    with open(FILE_NAME,'w') as f:
        json.dump(data,f,indent=4)
    return {"message":"Student saqlandi!","student":student}
@app.get("/students")
def get_students():
    with open(FILE_NAME,"r") as f:
        data=json.load(f)
    return {"students":data}

