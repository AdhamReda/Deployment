from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI()
submissions = []                       # in-memory store, "for now"

class Submission(BaseModel):
    name: str
    age: int
    agree: bool
    flavor: str

@app.post("/submit")
def submit(s: Submission):
    submissions.append(s.model_dump())
    return {"stored": len(submissions)}

@app.get("/submissions")
def get_submissions():
    return submissions


@app.delete("/submissions/{index}")
def delete_submission(index: int):
    if index < 0 or index >= len(submissions):
        raise HTTPException(status_code=404,detail="submission not found")
    removed = submissions.pop(index)
    return {"deleted": removed}


@app.delete("/submissions")
def delete_all_submissions():
    count=len(submissions)
    submissions.clear()
    return {"deleted": count}