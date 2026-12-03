from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {"Welcome": "Welcome to my first OCR project"}

