from fastapi import FastAPI

app = FastAPI(title="Final Project Calculator")


@app.get("/")
def home():
    return {"message": "Welcome to the Final Project Calculator"}


@app.get("/health")
def health():
    return {"status": "healthy"}
