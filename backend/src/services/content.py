"""Content loading service for JSON and Markdown files."""

import json
from datetime import timedelta
from functools import lru_cache
from pathlib import Path
from typing import Any

import frontmatter

from ..models.content import (
    BlogCategory,
    BlogPost,
    Portfolio,
    PricingInfo,
    ProcessStep,
    Service,
    SideProject,
    TeamMember,
    Video,
)

# Base path for content files
CONTENT_DIR = Path(__file__).parent.parent.parent / "content"


class ContentService:
    """Service for loading content from files."""

    def __init__(self, content_dir: Path = CONTENT_DIR) -> None:
        """Initialize with content directory."""
        self.content_dir = content_dir
        self._cache: dict[str, tuple[Any, float]] = {}
        self._cache_ttl = timedelta(minutes=5).total_seconds()

    def _load_json(self, path: Path) -> Any:
        """Load JSON file."""
        if not path.exists():
            return None
        with open(path, encoding="utf-8") as f:
            return json.load(f)

    def _load_markdown(self, path: Path) -> dict[str, Any] | None:
        """Load Markdown file with frontmatter."""
        if not path.exists():
            return None
        post = frontmatter.load(path)
        return {
            **post.metadata,
            "content": post.content,
        }

    # Services
    def get_services(self) -> list[Service]:
        """Get all services."""
        data = self._load_json(self.content_dir / "data" / "services.json")
        if not data:
            return []
        services = [Service(**s) for s in data.get("services", [])]
        return sorted(services, key=lambda s: s.order)

    # Portfolio
    def get_portfolio_list(self, featured_only: bool = False) -> list[Portfolio]:
        """Get portfolio list."""
        portfolio_dir = self.content_dir / "portfolio"
        if not portfolio_dir.exists():
            return []

        portfolios: list[Portfolio] = []
        for file_path in portfolio_dir.glob("*.json"):
            data = self._load_json(file_path)
            if data:
                portfolio = Portfolio(**data)
                if not featured_only or portfolio.featured:
                    portfolios.append(portfolio)

        return sorted(portfolios, key=lambda p: p.order)

    def get_portfolio_by_id(self, portfolio_id: str) -> Portfolio | None:
        """Get portfolio by ID."""
        file_path = self.content_dir / "portfolio" / f"{portfolio_id}.json"
        data = self._load_json(file_path)
        if data:
            return Portfolio(**data)
        return None

    # Blog
    def get_blog_posts(
        self,
        category: BlogCategory | None = None,
        tag: str | None = None,
        page: int = 1,
        page_size: int = 10,
    ) -> tuple[list[BlogPost], int]:
        """Get blog posts with filtering and pagination."""
        blog_dir = self.content_dir / "blog"
        if not blog_dir.exists():
            return [], 0

        posts: list[BlogPost] = []
        for file_path in blog_dir.glob("*.md"):
            data = self._load_markdown(file_path)
            if data and data.get("is_published", True):
                try:
                    post = BlogPost(**data)
                    # Apply filters
                    if category and post.category != category:
                        continue
                    if tag and tag not in post.tags:
                        continue
                    posts.append(post)
                except Exception:
                    continue  # Skip invalid posts

        # Sort by date descending
        posts.sort(key=lambda p: p.published_at, reverse=True)

        # Pagination
        total = len(posts)
        start = (page - 1) * page_size
        end = start + page_size

        return posts[start:end], total

    def get_blog_post_by_id(self, post_id: str) -> BlogPost | None:
        """Get blog post by ID."""
        blog_dir = self.content_dir / "blog"
        if not blog_dir.exists():
            return None

        # Search for the post file
        for file_path in blog_dir.glob("*.md"):
            data = self._load_markdown(file_path)
            if data and data.get("id") == post_id:
                return BlogPost(**data)

        return None

    def get_blog_categories(self) -> list[dict[str, Any]]:
        """Get blog categories with counts."""
        posts, _ = self.get_blog_posts(page_size=1000)
        category_counts: dict[str, int] = {}
        for post in posts:
            category_counts[post.category.value] = (
                category_counts.get(post.category.value, 0) + 1
            )

        return [
            {"id": cat, "name": cat.upper(), "count": count}
            for cat, count in category_counts.items()
        ]

    def get_blog_tags(self) -> list[dict[str, Any]]:
        """Get blog tags with counts."""
        posts, _ = self.get_blog_posts(page_size=1000)
        tag_counts: dict[str, int] = {}
        for post in posts:
            for tag in post.tags:
                tag_counts[tag] = tag_counts.get(tag, 0) + 1

        return [
            {"name": tag, "count": count}
            for tag, count in sorted(tag_counts.items(), key=lambda x: -x[1])
        ]

    # Videos
    def get_videos(self) -> list[Video]:
        """Get all videos."""
        data = self._load_json(self.content_dir / "data" / "videos.json")
        if not data:
            return []
        videos = [Video(**v) for v in data.get("videos", [])]
        return sorted(videos, key=lambda v: v.order)

    # Team
    def get_team(self) -> dict[str, Any]:
        """Get team info with members."""
        data = self._load_json(self.content_dir / "data" / "team.json")
        if not data:
            return {"story": "", "members": []}

        members = [TeamMember(**m) for m in data.get("members", [])]
        members.sort(key=lambda m: m.order)

        return {
            "story": data.get("story", ""),
            "members": members,
        }

    # Side Projects
    def get_projects(self) -> list[SideProject]:
        """Get all side projects."""
        data = self._load_json(self.content_dir / "data" / "projects.json")
        if not data:
            return []
        projects = [SideProject(**p) for p in data.get("projects", [])]
        return sorted(projects, key=lambda p: p.order)

    # Process
    def get_process(self) -> dict[str, Any]:
        """Get process steps and pricing info."""
        data = self._load_json(self.content_dir / "data" / "process.json")
        if not data:
            return {"steps": [], "pricing": []}

        steps = [ProcessStep(**s) for s in data.get("steps", [])]
        steps.sort(key=lambda s: s.order)

        pricing = [PricingInfo(**p) for p in data.get("pricing", [])]

        return {
            "steps": steps,
            "pricing": pricing,
        }


@lru_cache
def get_content_service() -> ContentService:
    """Get cached content service instance."""
    return ContentService()
