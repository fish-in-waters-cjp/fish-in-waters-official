"""Side projects API endpoints."""

from fastapi import APIRouter, Depends

from ..models.content import SideProject
from ..models.response import ApiResponse
from ..services.content import ContentService, get_content_service

router = APIRouter(tags=["projects"])


@router.get("/projects", response_model=ApiResponse[list[SideProject]])
async def get_projects(
    content_service: ContentService = Depends(get_content_service),
) -> ApiResponse[list[SideProject]]:
    """Get all side projects.

    Args:
        content_service: Content service dependency

    Returns:
        API response with list of projects
    """
    projects = content_service.get_projects()
    return ApiResponse(success=True, data=projects)
