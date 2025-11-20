# 資料模型: 混水摸魚品牌官網

**Branch**: `001-brand-website` | **Date**: 2025-11-20

## 模型總覽

本文件定義品牌官網所需的資料實體、欄位、驗證規則與關聯。採用 Pydantic（後端）與 TypeScript（前端）實作型別安全。

---

## 1. 核心實體

### 1.1 Service（服務）

服務項目資料，展示於服務介紹頁面。

**來源**: JSON 檔案 (`backend/content/data/services.json`)

```python
# backend/src/models/content.py
from pydantic import BaseModel, Field
from typing import Optional

class Service(BaseModel):
    """服務項目資料模型"""
    id: str = Field(..., description="唯一識別碼", example="web-development")
    name: str = Field(..., min_length=1, max_length=50, description="服務名稱")
    description: str = Field(..., min_length=10, max_length=500, description="服務描述")
    use_cases: list[str] = Field(..., min_length=1, description="適用情境列表")
    value_proposition: str = Field(..., min_length=10, max_length=300, description="價值主張")
    icon: str = Field(..., description="圖示名稱或路徑")
    order: int = Field(default=0, ge=0, description="顯示順序")
```

```typescript
// frontend/src/types/content.ts
export interface Service {
  id: string
  name: string
  description: string
  useCases: string[]
  valueProposition: string
  icon: string
  order: number
}
```

---

### 1.2 Portfolio（作品案例）

作品案例資料，展示於作品頁面。

**來源**: JSON 檔案 (`backend/content/portfolio/*.json`)

```python
# backend/src/models/content.py
from pydantic import BaseModel, Field, HttpUrl
from typing import Optional
from datetime import date

class PortfolioMedia(BaseModel):
    """作品媒體資料"""
    type: str = Field(..., pattern="^(image|video|link)$", description="媒體類型")
    url: str = Field(..., description="媒體 URL")
    alt: Optional[str] = Field(None, description="替代文字")
    thumbnail: Optional[str] = Field(None, description="縮圖 URL")

class Portfolio(BaseModel):
    """作品案例資料模型"""
    id: str = Field(..., description="唯一識別碼（slug）")
    title: str = Field(..., min_length=1, max_length=100, description="專案名稱")
    client: Optional[str] = Field(None, max_length=100, description="客戶名稱")
    description: str = Field(..., min_length=10, max_length=1000, description="專案描述")
    challenge: str = Field(..., description="專案背景/挑戰")
    solution: str = Field(..., description="解決方案")
    outcome: str = Field(..., description="成果說明")
    technologies: list[str] = Field(default=[], description="使用技術")
    media: list[PortfolioMedia] = Field(default=[], description="媒體資料")
    project_url: Optional[HttpUrl] = Field(None, description="專案連結")
    date_completed: Optional[date] = Field(None, description="完成日期")
    featured: bool = Field(default=False, description="是否為精選")
    order: int = Field(default=0, ge=0, description="顯示順序")
```

```typescript
// frontend/src/types/content.ts
export interface PortfolioMedia {
  type: 'image' | 'video' | 'link'
  url: string
  alt?: string
  thumbnail?: string
}

export interface Portfolio {
  id: string
  title: string
  client?: string
  description: string
  challenge: string
  solution: string
  outcome: string
  technologies: string[]
  media: PortfolioMedia[]
  projectUrl?: string
  dateCompleted?: string
  featured: boolean
  order: number
}
```

---

### 1.3 BlogPost（部落格文章）

部落格文章資料，支援 Markdown 內容。

**來源**: Markdown 檔案 with frontmatter (`backend/content/blog/*.md`)

```python
# backend/src/models/content.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import date
from enum import Enum

class BlogCategory(str, Enum):
    """文章分類"""
    SDD = "sdd"
    PRODUCT = "product"

class BlogPost(BaseModel):
    """部落格文章資料模型"""
    id: str = Field(..., description="唯一識別碼（slug）")
    title: str = Field(..., min_length=1, max_length=200, description="文章標題")
    excerpt: str = Field(..., min_length=10, max_length=500, description="文章摘要")
    content: str = Field(..., min_length=1, description="Markdown 內容")
    author: str = Field(..., description="作者名稱")
    category: BlogCategory = Field(..., description="文章分類")
    tags: list[str] = Field(default=[], description="標籤列表")
    published_at: date = Field(..., description="發布日期")
    updated_at: Optional[date] = Field(None, description="更新日期")
    cover_image: Optional[str] = Field(None, description="封面圖片 URL")
    reading_time: int = Field(default=5, ge=1, description="預估閱讀時間（分鐘）")
    is_published: bool = Field(default=True, description="是否已發布")
```

```typescript
// frontend/src/types/content.ts
export type BlogCategory = 'sdd' | 'product'

export interface BlogPost {
  id: string
  title: string
  excerpt: string
  content: string
  author: string
  category: BlogCategory
  tags: string[]
  publishedAt: string
  updatedAt?: string
  coverImage?: string
  readingTime: number
  isPublished: boolean
}

export interface BlogPostSummary {
  id: string
  title: string
  excerpt: string
  author: string
  category: BlogCategory
  tags: string[]
  publishedAt: string
  coverImage?: string
  readingTime: number
}
```

---

### 1.4 Video（YouTube 影片）

YouTube 影片資料。

**來源**: JSON 檔案 (`backend/content/data/videos.json`)

```python
# backend/src/models/content.py
from pydantic import BaseModel, Field

class Video(BaseModel):
    """YouTube 影片資料模型"""
    id: str = Field(..., description="YouTube 影片 ID")
    title: str = Field(..., min_length=1, max_length=200, description="影片標題")
    description: str = Field(..., max_length=1000, description="影片簡介")
    thumbnail: str = Field(..., description="縮圖 URL")
    duration: Optional[str] = Field(None, description="影片長度")
    published_at: Optional[date] = Field(None, description="發布日期")
    order: int = Field(default=0, ge=0, description="顯示順序")
```

```typescript
// frontend/src/types/content.ts
export interface Video {
  id: string
  title: string
  description: string
  thumbnail: string
  duration?: string
  publishedAt?: string
  order: number
}
```

---

### 1.5 TeamMember（團隊成員）

團隊成員資料，展示於關於我們頁面。

**來源**: JSON 檔案 (`backend/content/data/team.json`)

```python
# backend/src/models/content.py
from pydantic import BaseModel, Field, HttpUrl
from typing import Optional

class SocialLinks(BaseModel):
    """社群連結"""
    github: Optional[HttpUrl] = None
    linkedin: Optional[HttpUrl] = None
    twitter: Optional[HttpUrl] = None
    website: Optional[HttpUrl] = None

class TeamMember(BaseModel):
    """團隊成員資料模型"""
    id: str = Field(..., description="唯一識別碼")
    name: str = Field(..., min_length=1, max_length=50, description="姓名")
    role: str = Field(..., max_length=100, description="角色/職稱")
    specialties: list[str] = Field(..., min_length=1, description="專長列表")
    bio: str = Field(..., min_length=10, max_length=500, description="個人簡介")
    avatar: str = Field(..., description="頭像圖片 URL")
    social_links: SocialLinks = Field(default_factory=SocialLinks, description="社群連結")
    order: int = Field(default=0, ge=0, description="顯示順序")
```

```typescript
// frontend/src/types/content.ts
export interface SocialLinks {
  github?: string
  linkedin?: string
  twitter?: string
  website?: string
}

export interface TeamMember {
  id: string
  name: string
  role: string
  specialties: string[]
  bio: string
  avatar: string
  socialLinks: SocialLinks
  order: number
}
```

---

### 1.6 SideProject（個人專案）

團隊的 Side Project 資料。

**來源**: JSON 檔案 (`backend/content/data/projects.json`)

```python
# backend/src/models/content.py
from pydantic import BaseModel, Field, HttpUrl
from typing import Optional
from enum import Enum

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
    url: Optional[HttpUrl] = Field(None, description="專案網站連結")
    github_url: Optional[HttpUrl] = Field(None, description="GitHub 連結")
    status: ProjectStatus = Field(default=ProjectStatus.ACTIVE, description="專案狀態")
    technologies: list[str] = Field(default=[], description="使用技術")
    thumbnail: Optional[str] = Field(None, description="縮圖 URL")
    order: int = Field(default=0, ge=0, description="顯示順序")
```

```typescript
// frontend/src/types/content.ts
export type ProjectStatus = 'active' | 'completed' | 'archived'

export interface SideProject {
  id: string
  name: string
  description: string
  url?: string
  githubUrl?: string
  status: ProjectStatus
  technologies: string[]
  thumbnail?: string
  order: number
}
```

---

### 1.7 ContactSubmission（聯絡表單）

聯絡表單提交資料。

**來源**: API 請求（不儲存於檔案，直接發送郵件）

```python
# backend/src/models/contact.py
from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime

class ContactSubmission(BaseModel):
    """聯絡表單提交資料模型"""
    name: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="姓名"
    )
    email: EmailStr = Field(
        ...,
        description="電子郵件"
    )
    company: Optional[str] = Field(
        None,
        max_length=100,
        description="公司名稱（選填）"
    )
    message: str = Field(
        ...,
        min_length=10,
        max_length=5000,
        description="需求描述"
    )

class ContactSubmissionResponse(BaseModel):
    """聯絡表單回應"""
    success: bool
    message: str
```

```typescript
// frontend/src/types/contact.ts
export interface ContactSubmission {
  name: string
  email: string
  company?: string
  message: string
}

export interface ContactSubmissionResponse {
  success: boolean
  message: string
}
```

**驗證規則**:
- name: 必填，1-100 字元
- email: 必填，有效 email 格式
- company: 選填，最多 100 字元
- message: 必填，10-5000 字元

---

### 1.8 ProcessStep（接案流程）

接案流程步驟資料。

**來源**: JSON 檔案 (`backend/content/data/process.json`)

```python
# backend/src/models/content.py
from pydantic import BaseModel, Field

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
    notes: Optional[str] = Field(None, description="備註")
```

```typescript
// frontend/src/types/content.ts
export interface ProcessStep {
  id: string
  title: string
  description: string
  icon: string
  order: number
}

export interface PricingInfo {
  serviceType: string
  priceRange: string
  unit: string
  notes?: string
}
```

---

## 2. 輔助型別

### 2.1 API 回應包裝

```python
# backend/src/models/response.py
from pydantic import BaseModel
from typing import Generic, TypeVar, Optional

T = TypeVar('T')

class ApiResponse(BaseModel, Generic[T]):
    """API 回應包裝"""
    success: bool
    data: Optional[T] = None
    error: Optional[str] = None

class PaginatedResponse(BaseModel, Generic[T]):
    """分頁回應包裝"""
    items: list[T]
    total: int
    page: int
    page_size: int
    total_pages: int
```

```typescript
// frontend/src/types/api.ts
export interface ApiResponse<T> {
  success: boolean
  data?: T
  error?: string
}

export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  pageSize: number
  totalPages: number
}
```

### 2.2 主題設定

```typescript
// frontend/src/types/theme.ts
export type Theme = 'light' | 'dark'

export interface ThemeColors {
  primary: string
  secondary: string
  background: string
  surface: string
  text: string
  textSecondary: string
}
```

---

## 3. 資料關聯

```
┌─────────────┐
│   Service   │
└─────────────┘
      │
      │ referenced by
      ▼
┌─────────────┐     ┌─────────────┐
│  Portfolio  │ ◄── │ TeamMember  │
└─────────────┘     └─────────────┘
                          │
                          │ author
                          ▼
                    ┌─────────────┐
                    │  BlogPost   │
                    └─────────────┘
                          │
                          │ tag relationship
                          ▼
                    ┌─────────────┐
                    │ SideProject │
                    └─────────────┘
```

**關聯說明**:
- Portfolio 可能關聯 Service（使用的服務類型）
- BlogPost 有 author 欄位對應 TeamMember
- SideProject 可能由特定 TeamMember 開發（但目前設計為團隊專案）

---

## 4. 資料驗證摘要

| 實體 | 必填欄位 | 特殊驗證 |
|------|----------|----------|
| Service | id, name, description, use_cases, value_proposition, icon | description: 10-500 字 |
| Portfolio | id, title, description, challenge, solution, outcome | description: 10-1000 字 |
| BlogPost | id, title, excerpt, content, author, category, published_at | excerpt: 10-500 字 |
| Video | id, title, description, thumbnail | description: 最多 1000 字 |
| TeamMember | id, name, role, specialties, bio, avatar | bio: 10-500 字 |
| SideProject | id, name, description | description: 10-500 字 |
| ContactSubmission | name, email, message | email 格式驗證, message: 10-5000 字 |
| ProcessStep | id, title, description, icon, order | description: 10-500 字 |

---

## 5. 內容檔案範例

### 5.1 部落格文章 Markdown

```markdown
---
title: "Vue 3 Composition API 最佳實踐"
excerpt: "深入探討 Vue 3 Composition API 的設計模式與使用技巧"
author: "member-1"
category: "sdd"
tags: ["vue", "javascript", "frontend"]
published_at: "2024-01-15"
cover_image: "/images/blog/vue3-composition.jpg"
reading_time: 8
is_published: true
---

## 前言

本文將介紹 Vue 3 Composition API 的最佳實踐...
```

### 5.2 服務資料 JSON

```json
{
  "services": [
    {
      "id": "web-development",
      "name": "網站製作",
      "description": "從企業官網到複雜的 Web 應用程式，我們提供完整的網站開發服務...",
      "use_cases": [
        "企業品牌官網",
        "電商平台",
        "內部管理系統"
      ],
      "value_proposition": "結合現代技術與使用者體驗設計，打造高效能、易維護的網站",
      "icon": "globe",
      "order": 1
    }
  ]
}
```
