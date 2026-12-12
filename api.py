from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
import requests

app = FastAPI()
submissions = []                       # in-memory store, "for now"
OLLAMA_URL = "http://localhost:11434/api/generate"




class Submission(BaseModel):
    name: str
    age: int
    agree: bool
    flavor: str

class Question(BaseModel):
    question: str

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

@app.put("/submissions/{index}")
def update_submissions(index : int, s:Submission):
    if index < 0 or index >= len(submissions):
            raise HTTPException(status_code=404,detail="submission not found")
    submissions[index]=s.model_dump()
    return {"updated": submissions[index]}

@app.post("/summarize")
def summarize(q: Question):
    if not submissions:
        raise HTTPException(status_code=400, detail="No Submission to summarize")


    rows="\n".join(f"- {s["name"]}, age :{s["age"]}, {s["flavor"]}"  for s in submissions)
    prompt = f"Data:\n{rows}\n\nQuestion: {q.question}"



    try:
        r=requests.post(OLLAMA_URL,json={
            "model":"llama3.2",
            "system": "You answer questions about form submissions. "
            "Reply in 1-3 plain English sentences. Never write code.",
            "prompt": prompt,
            "stream":False
        },timeout=60)
    except requests.exceptions.ConnectionError:
        raise HTTPException(status_code=503, detail="Ollama isn't running")
    return {"summary":r.json()["response"]}
