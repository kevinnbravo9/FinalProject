from fastapi import FastAPI
from app.auth.routes import router as auth_router
from app.operations.routes import router as calculation_router
from app.operations.reports import router as report_router


app = FastAPI(title="Final Project Calculator")

app.include_router(auth_router)
app.include_router(calculation_router)
app.include_router(report_router)


@app.get("/")
def home():
    return {"message": "Welcome to the Final Project Calculator"}


@app.get("/health")
def health():
    return {"status": "healthy"}
