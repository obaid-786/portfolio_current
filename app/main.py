
"""
FastAPI application entry point.

Wires together routing, static files, templates, logging,
error handling, and security middleware.

Compatible with Vercel serverless deployment and local Uvicorn.
"""

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from .config import get_settings
from .logger import configure_logging, logger
from .routes import api, pages




BASE_DIR = Path(__file__).resolve().parent.parent
RESUME_PATH = BASE_DIR / "static" / "resume" / "resume.pdf"
# Load settings and configure logging.
settings = get_settings()
configure_logging(debug=settings.debug)

settings = get_settings()
configure_logging(debug=settings.debug)


# Create FastAPI application.
app = FastAPI(
    title=settings.app_name,
    docs_url="/docs" if settings.debug else None,
    redoc_url=None,
)


# Serve static assets (CSS, JS, images, resume, favicon).
app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static",
)


# Configure Jinja2 templates.
templates = Jinja2Templates(
    directory=BASE_DIR / "templates"
)


# Register application routers.
app.include_router(pages.router)
app.include_router(api.router)

# ------------------------------------------------------------------
# Resume: forced download endpoint
# ------------------------------------------------------------------
@app.get("/resume/download", name="resume_download")
async def download_resume():
    """Serve the resume as an attachment so the browser downloads it."""
    if not RESUME_PATH.exists():
        logger.error("Resume not found at %s", RESUME_PATH)
        return HTMLResponse("Resume not available", status_code=404)

    return FileResponse(
        path=RESUME_PATH,
        media_type="application/pdf",
        filename="Obaidullah-Siddiqui-Resume.pdf",
        headers={
            "Content-Disposition": 'attachment; filename="Obaidullah-Siddiqui-Resume.pdf"'
        },
    )


# ------------------------------------------------------------------
# Resume: inline view endpoint (opens in browser tab)
# ------------------------------------------------------------------
@app.get("/resume/view", name="resume_view")
async def view_resume():
    """Serve the resume inline so it opens in the browser."""
    if not RESUME_PATH.exists():
        logger.error("Resume not found at %s", RESUME_PATH)
        return HTMLResponse("Resume not available", status_code=404)

    return FileResponse(
        path=RESUME_PATH,
        media_type="application/pdf",
        filename="Obaidullah-Siddiqui-Resume.pdf",
        headers={
            "Content-Disposition": 'inline; filename="Obaidullah-Siddiqui-Resume.pdf"'
        },
    )


@app.on_event("startup")
async def on_startup() -> None:
    """Log application startup information."""
    logger.info(
        "Starting %s (env=%s)",
        settings.app_name,
        settings.environment,
    )


@app.exception_handler(404)
async def not_found_handler(
    request: Request,
    exc
) -> HTMLResponse:
    """Render a custom 404 page."""

    return templates.TemplateResponse(
        "404.html",
        {
            "request": request,
            "site_url": settings.site_url,
        },
        status_code=404,
    )


@app.exception_handler(500)
async def server_error_handler(
    request: Request,
    exc
) -> HTMLResponse:
    """Handle internal server errors without exposing internals."""

    logger.exception("Unhandled server error: %s", exc)

    return templates.TemplateResponse(
        "404.html",
        {
            "request": request,
            "site_url": settings.site_url,
            "is_error": True,
        },
        status_code=500,
    )
