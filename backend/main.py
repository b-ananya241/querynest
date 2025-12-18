from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "QueryNest backend is running"}

@app.get("/questions")
def get_questions():
    return [
        {"id": 1, "title": "What is FastAPI?"},
        {"id": 2, "title": "How does React work?"}
    ]
