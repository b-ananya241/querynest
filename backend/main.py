from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "QueryNest backend is running"}

@app.get("/questions")
def get_questions():
    return [
        {"id": 1, "title": "What is FastAPI?"},
        {"id": 2, "title": "How does React work?"}
    ]
