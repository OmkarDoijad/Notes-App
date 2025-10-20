from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
from fastapi import Response
import os

load_dotenv()                                              # Load environment variables from .env file
DATABASE_URL = os.getenv("DATABASE_URL")                    # Get the database URL from environment variables

engine = create_engine(DATABASE_URL, echo=True, future=True)    # Create a SQLAlchemy engine

app = FastAPI()                                              # Initialize FastAPI application

app.add_middleware(                                           # Lets your React app (running on another port) access this API.        
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

with engine.begin() as conn:                                   # Create the notes table if it doesn't exist  
    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS notes (
            id SERIAL PRIMARY KEY,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        );
    """))

@app.get("/")                                                    # When you visit /, it just returns a message to confirm the backend is working.      
def home():
    return {"message": "Backend is running"}

@app.get("/notes")                                            # When someone calls /notes, it fetches all notes from the database and returns them as JSON.  
def get_notes():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM notes ORDER BY id DESC"))
        return [dict(row._mapping) for row in result]

@app.post("/notes")                                           # When someone posts to /notes with a note, it inserts that note into the database.
def create_note(note: dict):
    title = note.get("title")
    content = note.get("content")
    if not title or not content:                              #Checks if both title and content exist; otherwise gives an error.
        raise HTTPException(status_code=400, detail="Missing title or content")

    with engine.begin() as conn:                             # Inserts the new note into the notes table.
        conn.execute(
            text("INSERT INTO notes (title, content) VALUES (:t, :c)"),
            {"t": title, "c": content},
        )
    return {"message": "Note created ✅"}                      # Sends a confirmation message back.



@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int):
    with engine.begin() as conn:
        conn.execute(text("DELETE FROM notes WHERE id = :id"), {"id": note_id})
    return Response(status_code=204)

