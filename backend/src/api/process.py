"""Process and pricing API endpoints."""

from fastapi import APIRouter, Depends

from ..models.response import ApiResponse
from ..services.content import ContentService, get_content_service

router = APIRouter(tags=["process"])


@router.get("/process", response_model=ApiResponse[dict])
async def get_process(
    content_service: ContentService = Depends(get_content_service),
) -> ApiResponse[dict]:
    """Get process steps and pricing information.

    Args:
        content_service: Content service dependency

    Returns:
        API response with process steps and pricing info
    """
    process_info = content_service.get_process()
    return ApiResponse(success=True, data=process_info)
