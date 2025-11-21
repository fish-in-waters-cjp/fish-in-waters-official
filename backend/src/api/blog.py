"""Blog API endpoints."""

from fastapi import APIRouter, Depends, HTTPException, Query

from ..models.content import BlogPost
from ..models.response import ApiResponse, PaginatedResponse
from ..services.content import ContentService, get_content_service

router = APIRouter(tags=["blog"])


@router.get("/blog", response_model=ApiResponse[PaginatedResponse[BlogPost]])
async def get_blog_posts(
    category: str | None = None,
    tag: str | None = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=50),
    content_service: ContentService = Depends(get_content_service),
) -> ApiResponse[PaginatedResponse[BlogPost]]:
    """Get blog posts with filtering and pagination.

    Args:
        category: Filter by category (optional)
        tag: Filter by tag (optional)
        page: Page number (default: 1)
        page_size: Items per page (default: 10, max: 50)
        content_service: Content service dependency

    Returns:
        Paginated response with blog posts
    """
    posts, total = content_service.get_blog_posts(
        category=category,
        tag=tag,
        page=page,
        page_size=page_size,
    )

    total_pages = (total + page_size - 1) // page_size

    return ApiResponse(
        success=True,
        data=PaginatedResponse(
            items=posts,
            total=total,
            page=page,
            page_size=page_size,
            total_pages=total_pages,
        ),
    )


@router.get("/blog/{post_id}", response_model=ApiResponse[BlogPost])
async def get_blog_post(
    post_id: str,
    content_service: ContentService = Depends(get_content_service),
) -> ApiResponse[BlogPost]:
    """Get blog post by ID.

    Args:
        post_id: Blog post ID
        content_service: Content service dependency

    Returns:
        API response with blog post

    Raises:
        HTTPException: 404 if post not found
    """
    post = content_service.get_blog_post_by_id(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Blog post not found")
    return ApiResponse(success=True, data=post)


@router.get("/blog/categories", response_model=ApiResponse[list[dict]])
async def get_blog_categories(
    content_service: ContentService = Depends(get_content_service),
) -> ApiResponse[list[dict]]:
    """Get blog categories with counts.

    Args:
        content_service: Content service dependency

    Returns:
        API response with category list
    """
    categories = content_service.get_blog_categories()
    return ApiResponse(success=True, data=categories)


@router.get("/blog/tags", response_model=ApiResponse[list[dict]])
async def get_blog_tags(
    content_service: ContentService = Depends(get_content_service),
) -> ApiResponse[list[dict]]:
    """Get blog tags with counts.

    Args:
        content_service: Content service dependency

    Returns:
        API response with tag list
    """
    tags = content_service.get_blog_tags()
    return ApiResponse(success=True, data=tags)
