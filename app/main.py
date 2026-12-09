from fastapi import FastAPI
from app.auth.routes import router as auth_router


app = FastAPI(title="Final Project Calculator")

app.include_router(auth_router)


@app.get("/")
def home():
    return {"message": "Welcome to the Final Project Calculator"}


@app.get("/health")
def health():
    return {"status": "healthy"}
