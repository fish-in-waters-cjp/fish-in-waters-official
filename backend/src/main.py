"""FastAPI application entry point."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import get_settings

settings = get_settings()

app = FastAPI(
    title="混水摸魚 API",
    description="混水摸魚品牌官網後端 API",
    version="0.1.0",
    docs_url="/docs" if settings.debug else None,
    redoc_url="/redoc" if settings.debug else None,
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "healthy"}


# API routes
from .api import blog, contact, portfolio, process, projects, services, team, videos

app.include_router(services.router, prefix="/api/v1")
app.include_router(portfolio.router, prefix="/api/v1")
app.include_router(process.router, prefix="/api/v1")
app.include_router(contact.router, prefix="/api/v1")
app.include_router(videos.router, prefix="/api/v1")
app.include_router(blog.router, prefix="/api/v1")
app.include_router(team.router, prefix="/api/v1")
app.include_router(projects.router, prefix="/api/v1")
# app.include_router(blog.router, prefix="/api/v1")
# app.include_router(videos.router, prefix="/api/v1")
# app.include_router(team.router, prefix="/api/v1")
# app.include_router(projects.router, prefix="/api/v1")
# app.include_router(process.router, prefix="/api/v1")
# app.include_router(contact.router, prefix="/api/v1")
