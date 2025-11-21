"""Videos API endpoints."""

from fastapi import APIRouter, Depends

from ..models.content import Video
from ..models.response import ApiResponse
from ..services.content import ContentService, get_content_service

router = APIRouter(tags=["videos"])


@router.get("/videos", response_model=ApiResponse[list[Video]])
async def get_videos(
    content_service: ContentService = Depends(get_content_service),
) -> ApiResponse[list[Video]]:
    """Get all videos.

    Args:
        content_service: Content service dependency

    Returns:
        API response with list of videos
    """
    videos = content_service.get_videos()
    return ApiResponse(success=True, data=videos)
