from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.auth.routes import router as auth_router
from app.operations.routes import router as calculation_router
from app.operations.reports import router as report_router


app = FastAPI(title="Final Project Calculator")

# Register the authentication, calculation, and report endpoints.
app.include_router(auth_router)
app.include_router(calculation_router)
app.include_router(report_router)

# Make frontend styles and JavaScript available to the browser.
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.get("/register", response_class=HTMLResponse)
def register_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="register.html"
    )


@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="login.html"
    )


@app.get("/health")
def health():
    """Provide a health endpoint for deployment checks."""
    return {"status": "healthy"}


@app.get("/dashboard", response_class=HTMLResponse)
def dashboard_page(request: Request):
    """Serve the dashboard without allowing browser caching."""
    # Protected API endpoints verify authentication separately.
    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        headers={"Cache-Control": "no-store"}
    )
