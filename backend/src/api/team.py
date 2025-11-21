"""Team API endpoints."""

from fastapi import APIRouter, Depends

from ..models.response import ApiResponse
from ..services.content import ContentService, get_content_service

router = APIRouter(tags=["team"])


@router.get("/team", response_model=ApiResponse[dict])
async def get_team(
    content_service: ContentService = Depends(get_content_service),
) -> ApiResponse[dict]:
    """Get team information with members.

    Args:
        content_service: Content service dependency

    Returns:
        API response with team info and members
    """
    team_info = content_service.get_team()
    return ApiResponse(success=True, data=team_info)
