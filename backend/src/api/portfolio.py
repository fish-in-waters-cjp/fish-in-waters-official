"""Portfolio API endpoints."""

from fastapi import APIRouter, Depends, HTTPException

from ..models.content import Portfolio
from ..models.response import ApiResponse
from ..services.content import ContentService, get_content_service

router = APIRouter(tags=["portfolio"])


@router.get("/portfolio", response_model=ApiResponse[list[Portfolio]])
async def get_portfolio_list(
    featured_only: bool = False,
    content_service: ContentService = Depends(get_content_service),
) -> ApiResponse[list[Portfolio]]:
    """Get portfolio list.

    Args:
        featured_only: If True, only return featured portfolio items
        content_service: Content service dependency

    Returns:
        API response with list of portfolio items
    """
    portfolios = content_service.get_portfolio_list(featured_only=featured_only)
    return ApiResponse(success=True, data=portfolios)


@router.get("/portfolio/{portfolio_id}", response_model=ApiResponse[Portfolio])
async def get_portfolio_detail(
    portfolio_id: str,
    content_service: ContentService = Depends(get_content_service),
) -> ApiResponse[Portfolio]:
    """Get portfolio detail by ID.

    Args:
        portfolio_id: Portfolio ID
        content_service: Content service dependency

    Returns:
        API response with portfolio detail

    Raises:
        HTTPException: 404 if portfolio not found
    """
    portfolio = content_service.get_portfolio_by_id(portfolio_id)
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    return ApiResponse(success=True, data=portfolio)
