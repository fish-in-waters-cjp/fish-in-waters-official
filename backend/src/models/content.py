"""Content models for the brand website."""

from datetime import date
from enum import Enum

from pydantic import BaseModel, Field, HttpUrl


class Service(BaseModel):
    """服務項目資料模型"""

    id: str = Field(..., description="唯一識別碼", examples=["web-development"])
    name: str = Field(..., min_length=1, max_length=50, description="服務名稱")
    description: str = Field(..., min_length=10, max_length=500, description="服務描述")
    use_cases: list[str] = Field(..., min_length=1, description="適用情境列表")
    value_proposition: str = Field(
        ..., min_length=10, max_length=300, description="價值主張"
    )
    icon: str = Field(..., description="圖示名稱或路徑")
    order: int = Field(default=0, ge=0, description="顯示順序")


class PortfolioMedia(BaseModel):
    """作品媒體資料"""

    type: str = Field(..., pattern="^(image|video|link)$", description="媒體類型")
    url: str = Field(..., description="媒體 URL")
    alt: str | None = Field(None, description="替代文字")
    thumbnail: str | None = Field(None, description="縮圖 URL")


class Portfolio(BaseModel):
    """作品案例資料模型"""

    id: str = Field(..., description="唯一識別碼（slug）")
    title: str = Field(..., min_length=1, max_length=100, description="專案名稱")
    client: str | None = Field(None, max_length=100, description="客戶名稱")
    description: str = Field(..., min_length=10, max_length=1000, description="專案描述")
    challenge: str = Field(..., description="專案背景/挑戰")
    solution: str = Field(..., description="解決方案")
    outcome: str = Field(..., description="成果說明")
    technologies: list[str] = Field(default=[], description="使用技術")
    media: list[PortfolioMedia] = Field(default=[], description="媒體資料")
    project_url: HttpUrl | None = Field(None, description="專案連結")
    date_completed: date | None = Field(None, description="完成日期")
    featured: bool = Field(default=False, description="是否為精選")
    order: int = Field(default=0, ge=0, description="顯示順序")


class BlogCategory(str, Enum):
    """文章分類"""

    SDD = "sdd"
    PRODUCT = "product"


class BlogPostSummary(BaseModel):
    """部落格文章摘要"""

    id: str = Field(..., description="唯一識別碼（slug）")
    title: str = Field(..., min_length=1, max_length=200, description="文章標題")
    excerpt: str = Field(..., min_length=10, max_length=500, description="文章摘要")
    author: str = Field(..., description="作者名稱")
    category: BlogCategory = Field(..., description="文章分類")
    tags: list[str] = Field(default=[], description="標籤列表")
    published_at: date = Field(..., description="發布日期")
    cover_image: str | None = Field(None, description="封面圖片 URL")
    reading_time: int = Field(default=5, ge=1, description="預估閱讀時間（分鐘）")


class BlogPost(BlogPostSummary):
    """部落格文章完整資料模型"""

    content: str = Field(..., min_length=1, description="Markdown 內容")
    updated_at: date | None = Field(None, description="更新日期")
    is_published: bool = Field(default=True, description="是否已發布")


class Video(BaseModel):
    """YouTube 影片資料模型"""

    id: str = Field(..., description="YouTube 影片 ID")
    title: str = Field(..., min_length=1, max_length=200, description="影片標題")
    description: str = Field(..., max_length=1000, description="影片簡介")
    thumbnail: str = Field(..., description="縮圖 URL")
    duration: str | None = Field(None, description="影片長度")
    published_at: date | None = Field(None, description="發布日期")
    order: int = Field(default=0, ge=0, description="顯示順序")


class SocialLinks(BaseModel):
    """社群連結"""

    github: HttpUrl | None = None
    linkedin: HttpUrl | None = None
    twitter: HttpUrl | None = None
    website: HttpUrl | None = None


class TeamMember(BaseModel):
    """團隊成員資料模型"""

    id: str = Field(..., description="唯一識別碼")
    name: str = Field(..., min_length=1, max_length=50, description="姓名")
    role: str = Field(..., max_length=100, description="角色/職稱")
    specialties: list[str] = Field(..., min_length=1, description="專長列表")
    bio: str = Field(..., min_length=10, max_length=500, description="個人簡介")
    avatar: str = Field(..., description="頭像圖片 URL")
    social_links: SocialLinks = Field(
        default_factory=SocialLinks, description="社群連結"
    )
    order: int = Field(default=0, ge=0, description="顯示順序")


class ProjectStatus(str, Enum):
    """專案狀態"""

    ACTIVE = "active"
    COMPLETED = "completed"
    ARCHIVED = "archived"


class SideProject(BaseModel):
    """Side Project 資料模型"""

    id: str = Field(..., description="唯一識別碼")
    name: str = Field(..., min_length=1, max_length=100, description="專案名稱")
    description: str = Field(..., min_length=10, max_length=500, description="專案描述")
    url: HttpUrl | None = Field(None, description="專案網站連結")
    github_url: HttpUrl | None = Field(None, description="GitHub 連結")
    status: ProjectStatus = Field(
        default=ProjectStatus.ACTIVE, description="專案狀態"
    )
    technologies: list[str] = Field(default=[], description="使用技術")
    thumbnail: str | None = Field(None, description="縮圖 URL")
    order: int = Field(default=0, ge=0, description="顯示順序")


class ProcessStep(BaseModel):
    """接案流程步驟資料模型"""

    id: str = Field(..., description="唯一識別碼")
    title: str = Field(..., min_length=1, max_length=50, description="步驟標題")
    description: str = Field(..., min_length=10, max_length=500, description="步驟說明")
    icon: str = Field(..., description="圖示名稱或路徑")
    order: int = Field(..., ge=0, description="顯示順序")


class PricingInfo(BaseModel):
    """報價資訊資料模型"""

    service_type: str = Field(..., description="服務類型")
    price_range: str = Field(..., description="價格範圍")
    unit: str = Field(..., description="計價單位")
    notes: str | None = Field(None, description="備註")
