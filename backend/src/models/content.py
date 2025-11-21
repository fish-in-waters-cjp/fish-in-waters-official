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


class PortfolioTestimonial(BaseModel):
    """作品案例推薦語"""

    quote: str = Field(..., description="推薦語")
    author: str = Field(..., description="作者")
    position: str | None = Field(None, description="作者職稱")


class Portfolio(BaseModel):
    """作品案例資料模型"""

    id: str = Field(..., description="唯一識別碼（slug）")
    title: str = Field(..., min_length=1, max_length=100, description="專案名稱")
    category: str | None = Field(None, description="作品類別")
    client: str | None = Field(None, max_length=100, description="客戶名稱")
    description: str = Field(..., min_length=10, max_length=1000, description="專案描述")
    technologies: list[str] = Field(default_factory=list, description="使用技術")
    highlights: list[str] = Field(default_factory=list, description="專案亮點")
    challenges: str | None = Field(None, description="專案背景/挑戰")
    solutions: str | None = Field(None, description="解決方案")
    results: str | None = Field(None, description="成果說明")
    images: list[str] = Field(default_factory=list, description="圖片列表")
    thumbnail: str | None = Field(None, description="縮圖 URL")
    featured: bool = Field(default=False, description="是否為精選")
    testimonial: PortfolioTestimonial | None = Field(None, description="客戶推薦")
    year: int | None = Field(None, description="完成年份")
    project_url: HttpUrl | None = Field(None, description="專案連結")
    order: int = Field(default=0, ge=0, description="顯示順序")


class BlogPostSummary(BaseModel):
    """部落格文章摘要"""

    id: str = Field(..., description="唯一識別碼（slug）")
    title: str = Field(..., min_length=1, max_length=200, description="文章標題")
    excerpt: str = Field(..., min_length=10, max_length=500, description="文章摘要")
    author: str = Field(..., description="作者名稱")
    category: str = Field(..., description="文章分類")
    tags: list[str] = Field(default_factory=list, description="標籤列表")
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

    id: str = Field(..., description="影片項目 ID")
    title: str = Field(..., min_length=1, max_length=200, description="影片標題")
    description: str = Field(..., max_length=1000, description="影片簡介")
    youtubeId: str = Field(..., description="YouTube 影片 ID")
    thumbnail: str = Field(..., description="縮圖 URL")
    duration: str | None = Field(None, description="影片長度")
    publishedAt: date | None = Field(None, description="發布日期")
    category: str | None = Field(None, description="影片分類")
    tags: list[str] = Field(default_factory=list, description="標籤")
    order: int = Field(default=0, ge=0, description="顯示順序")


class TeamMember(BaseModel):
    """團隊成員資料模型"""

    id: str | None = Field(None, description="唯一識別碼")
    name: str = Field(..., min_length=1, max_length=50, description="姓名")
    role: str = Field(..., max_length=100, description="角色/職稱")
    bio: str = Field(..., min_length=10, max_length=500, description="個人簡介")
    skills: list[str] = Field(default_factory=list, description="擅長領域")
    avatar: str = Field(..., description="頭像圖片 URL")
    github: HttpUrl | None = Field(None, description="GitHub 連結")
    linkedin: HttpUrl | None = Field(None, description="LinkedIn 連結")
    order: int = Field(default=0, ge=0, description="顯示順序")


class ProjectStatus(str, Enum):
    """專案狀態"""

    ACTIVE = "active"
    MAINTENANCE = "maintenance"
    COMPLETED = "completed"
    ARCHIVED = "archived"


class SideProject(BaseModel):
    """Side Project 資料模型"""

    id: str | None = Field(None, description="唯一識別碼")
    name: str = Field(..., min_length=1, max_length=100, description="專案名稱")
    description: str = Field(..., min_length=10, max_length=500, description="專案描述")
    tech_stack: list[str] = Field(default_factory=list, description="使用技術")
    github_url: HttpUrl | None = Field(None, description="GitHub 連結")
    demo_url: HttpUrl | None = Field(None, description="Demo 連結")
    status: ProjectStatus = Field(default=ProjectStatus.ACTIVE, description="專案狀態")
    thumbnail: str | None = Field(None, description="縮圖 URL")
    order: int = Field(default=0, ge=0, description="顯示順序")


class ProcessStep(BaseModel):
    """接案流程步驟資料模型"""

    id: str | None = Field(None, description="唯一識別碼")
    title: str = Field(..., min_length=1, max_length=50, description="步驟標題")
    description: str = Field(..., min_length=10, max_length=500, description="步驟說明")
    duration: str | None = Field(None, description="預估時間")
    details: list[str] = Field(default_factory=list, description="詳細內容")
    icon: str | None = Field(None, description="圖示名稱或路徑")
    order: int = Field(..., ge=0, description="顯示順序")


class PricingInfo(BaseModel):
    """報價資訊資料模型"""

    name: str = Field(..., description="方案名稱")
    basePrice: str = Field(..., description="起始價格")
    description: str = Field(..., description="方案描述")
    features: list[str] = Field(default_factory=list, description="包含功能")
    priceRange: str = Field(..., description="價格範圍")
