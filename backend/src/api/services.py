"""Services API endpoints."""

from fastapi import APIRouter, Depends

from ..models.response import ApiResponse
from ..models.content import Service
from ..services.content import ContentService, get_content_service

router = APIRouter(tags=["services"])


@router.get("/services", response_model=ApiResponse[list[Service]])
async def get_services(
    content_service: ContentService = Depends(get_content_service),
) -> ApiResponse[list[Service]]:
    """Get all services."""
    services = content_service.get_services()
    return ApiResponse(success=True, data=services)
