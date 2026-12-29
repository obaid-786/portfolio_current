"""
HTML page routes (server-side rendered via Jinja2).
"""

from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from .. import data
from ..config import get_settings

router = APIRouter()
templates = Jinja2Templates(directory="templates")


# ─────────────────────────────────────────────────────────────
# HOME — single page portfolio (unchanged)
# ─────────────────────────────────────────────────────────────
@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Render the single-page portfolio."""
    settings = get_settings()
    context = {
        "request": request,
        "site_url": settings.site_url,
        "hero": data.HERO,
        "about": data.ABOUT,
        "skills": data.SKILLS,
        "experience": data.EXPERIENCE,
        "education": data.EDUCATION,
        "projects": data.PROJECTS,
        "project_categories": data.PROJECT_CATEGORIES,
        "certifications": data.CERTIFICATIONS,
        "achievements": data.ACHIEVEMENTS,
        "contact": data.CONTACT,
    }
    return templates.TemplateResponse("index.html", context)


# ─────────────────────────────────────────────────────────────
# NEW: PROJECT DETAIL — /project/<slug>
# Looks up the project in data.PROJECTS by its `slug`,
# then merges the media (images + pdfs) from data.PROJECT_DETAILS.
# Returns 404 if the slug is unknown.
# ─────────────────────────────────────────────────────────────
@router.get("/project/{slug}", response_class=HTMLResponse, name="project_detail")
async def project_detail(request: Request, slug: str):
    """Render an individual project page with gallery + PDF viewers."""
    # 1) Find the project by slug
    project = next((p for p in data.PROJECTS if p.get("slug") == slug), None)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    # 2) Pull the media (default = empty lists so page still renders)
    details = getattr(data, "PROJECT_DETAILS", {}).get(
        slug, {"images": [], "pdfs": [],"colabs": []}
    )

    # 3) Render the detail template
    settings = get_settings()
    return templates.TemplateResponse(
        "project_detail.html",
        {
            "request": request,
            "site_url": settings.site_url,
            "project": project,
            "details": details,
        },
    )