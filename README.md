# Submission Form: FastAPI + Streamlit

A small learning project: a Streamlit form that sends data to a FastAPI backend.

## Features
- Submit a form (name, age, terms, flavor)
- View all submissions in a table
- Delete one submission or all of them

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/submit` | Add a submission |
| GET | `/submissions` | List all submissions |
| DELETE | `/submissions/{index}` | Delete one (404 if not found) |
| DELETE | `/submissions` | Delete all |

## Run Locally
```bash
pip install -r requirements.txt
uvicorn api:app --reload      # terminal 1: API → http://127.0.0.1:8000/docs
streamlit run app.py          # terminal 2: UI
```

## What I Learned
- FastAPI routes and decorators
- Connecting a Streamlit frontend to an API

> Data is stored in memory, so it resets when the server restarts.