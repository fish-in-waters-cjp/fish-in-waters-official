# 技術研究報告: 混水摸魚品牌官網

**Branch**: `001-brand-website` | **Date**: 2025-11-20

## 研究摘要

本文件記錄品牌官網開發前的技術研究，包含框架選擇、最佳實踐、整合模式等關鍵決策。

---

## 1. 前端架構決策

### 1.1 Vue 3 + Vite 組合

**Decision**: 使用 Vue 3 Composition API + Vite 作為前端框架

**Rationale**:
- Vue 3 Composition API 提供更好的邏輯復用與型別推導
- Vite 提供極快的 HMR（熱模組替換）與最佳化的 production build
- 生態系成熟，有豐富的元件庫與工具支援
- 符合團隊技術棧選擇

**Alternatives Considered**:
- Nuxt 3：SSR/SSG 支援更完整，但對於此小型品牌官網過於複雜，增加不必要的學習與維護成本
- React + Next.js：生態系更大，但團隊已選擇 Vue 技術棧
- Astro：適合內容導向靜態網站，但動態功能（主題切換、表單）整合較不直覺

### 1.2 TailwindCSS 樣式方案

**Decision**: 使用 TailwindCSS 實現所有樣式

**Rationale**:
- Utility-first 方法加速開發，減少 CSS 檔案膨脹
- 內建響應式設計工具（sm, md, lg, xl breakpoints）
- 內建深色模式支援（dark: prefix）
- 與 Vite 整合良好，支援 JIT 編譯
- 高度可客製化，易於實現品牌色彩系統

**Alternatives Considered**:
- UnoCSS：效能更好，但生態系較小
- CSS Modules：較傳統，需要更多手動維護
- Vuetify/Element Plus：元件庫過於制式，難以實現獨特的海洋視覺風格

### 1.3 狀態管理與路由

**Decision**: 使用 Pinia + Vue Router

**Rationale**:
- Pinia 是 Vue 3 官方推薦的狀態管理方案，取代 Vuex
- 更好的 TypeScript 支援與 Composition API 整合
- Vue Router 是標準選擇，支援 lazy loading 與 navigation guards

**State Management Strategy**:
- 主題偏好：localStorage + Pinia store
- 內容快取：Pinia store with API fetch
- 表單狀態：Component local state（避免過度工程）

---

## 2. 後端架構決策

### 2.1 FastAPI 框架

**Decision**: 使用 FastAPI 作為後端 API 框架

**Rationale**:
- 高效能（基於 Starlette + Pydantic）
- 自動生成 OpenAPI 文件
- 原生支援 async/await
- 內建資料驗證（Pydantic）
- 符合團隊 Python 技術棧

**Alternatives Considered**:
- Flask：更輕量但缺乏內建驗證與 async 支援
- Django：過於龐大，不適合小型 API
- Express.js：需要切換語言生態

### 2.2 檔案式內容管理

**Decision**: 使用 Markdown + JSON 檔案儲存內容，不使用資料庫

**Rationale**:
- 符合 spec 假設：「靜態或半靜態架構」
- 簡化部署與維護（無需資料庫服務）
- 內容可直接版本控制（Git）
- Markdown 適合技術文章撰寫
- JSON 適合結構化資料（服務、團隊、作品）

**Content Organization**:
```
backend/content/
├── blog/
│   ├── 2024-01-post-slug.md      # Frontmatter + content
│   └── ...
├── portfolio/
│   ├── project-name.json         # Project metadata + content
│   └── ...
└── data/
    ├── services.json             # 服務項目資料
    ├── team.json                 # 團隊成員資料
    ├── process.json              # 接案流程資料
    └── site-config.json          # 網站設定
```

**Alternatives Considered**:
- PostgreSQL：過度工程，增加部署複雜度
- SQLite：可行替代，但版本控制不便
- Headless CMS（Strapi, Contentful）：增加外部依賴與成本

### 2.3 電子郵件服務整合

**Decision**: 使用 SMTP 或第三方郵件服務（如 SendGrid, Resend）

**Rationale**:
- 聯絡表單需要發送通知郵件給團隊
- 第三方服務提供更好的送達率與追蹤
- 可透過環境變數設定，便於不同環境切換

**Implementation Pattern**:
```python
# Abstract email service interface
class EmailService(Protocol):
    async def send(self, to: str, subject: str, body: str) -> bool: ...

# Implementations
class SMTPEmailService: ...
class ResendEmailService: ...
```

---

## 3. 主題切換實作

### 3.1 深色/淺色模式策略

**Decision**: 系統偏好優先 + 手動切換 + localStorage 持久化

**Rationale**:
- 符合 FR-003（偵測系統偏好）與 FR-004（記住選擇）
- 使用 prefers-color-scheme media query 偵測系統偏好
- 手動切換覆蓋系統偏好並存入 localStorage
- 頁面載入時優先讀取 localStorage

**Implementation Pattern**:
```typescript
// useTheme composable
const getInitialTheme = (): 'light' | 'dark' => {
  const stored = localStorage.getItem('theme')
  if (stored) return stored as 'light' | 'dark'
  return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'
}
```

**TailwindCSS Configuration**:
```javascript
// tailwind.config.js
module.exports = {
  darkMode: 'class', // Use class strategy for manual control
  // ...
}
```

---

## 4. 效能最佳化策略

### 4.1 前端效能

**Bundle Optimization**:
- Vite 自動 code splitting 按 route 分割
- 動態載入非關鍵元件（lazy loading）
- Tree shaking 移除未使用程式碼
- 圖片最佳化：WebP 格式 + lazy loading + srcset

**Critical Path**:
- 首頁 critical CSS inline
- 字型 preload（如使用 Google Fonts）
- 關鍵資源 preconnect

**Caching Strategy**:
- 靜態資源長期快取（hashed filenames）
- API 回應適當快取（Cache-Control headers）

### 4.2 後端效能

**API Optimization**:
- FastAPI 原生 async 支援
- 內容檔案讀取快取（in-memory cache with TTL）
- 適當的 response compression（gzip/brotli）

**Content Caching Pattern**:
```python
from functools import lru_cache
from datetime import datetime, timedelta

class ContentService:
    _cache: dict = {}
    _cache_ttl = timedelta(minutes=5)

    async def get_posts(self) -> list[BlogPost]:
        # Cache with TTL for file-based content
        ...
```

---

## 5. YouTube 影片整合

### 5.1 嵌入策略

**Decision**: 使用 YouTube IFrame API 延遲載入

**Rationale**:
- 直接嵌入 iframe 會影響初始載入效能
- 使用縮圖 placeholder，點擊後才載入 player
- 符合 SC-006 首頁載入 < 3 秒目標

**Implementation Pattern**:
```vue
<template>
  <div @click="loadVideo" v-if="!loaded">
    <img :src="thumbnailUrl" :alt="title" />
    <PlayButton />
  </div>
  <iframe v-else :src="embedUrl" ... />
</template>
```

### 5.2 影片資料來源

**Decision**: 手動維護影片列表 JSON，不使用 YouTube Data API

**Rationale**:
- 避免 API quota 限制與額外複雜度
- 影片數量有限，手動維護可行
- 可精確控制顯示哪些影片與順序

**Alternatives Considered**:
- YouTube Data API：自動同步但增加複雜度與 API 限制
- RSS Feed：限制較多，資料格式不如 API

---

## 6. 無障礙（Accessibility）實作

### 6.1 WCAG 2.1 AA 合規

**Key Requirements**:
- 色彩對比：4.5:1（一般文字）, 3:1（大型文字）
- 鍵盤導航：所有互動元素可 focus 與操作
- ARIA labels：適當標記動態內容
- Skip links：跳至主要內容
- Focus indicators：清楚的 focus 樣式

**Color Palette Considerations**:
- 水藍色主色調需確保與白色背景對比足夠
- 深色模式需重新調校色彩對比
- 使用工具驗證：axe-core, Lighthouse

### 6.2 TailwindCSS 無障礙實踐

```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      colors: {
        // 確保對比度符合 WCAG
        primary: {
          light: '#0EA5E9', // sky-500, 需驗證對比
          dark: '#38BDF8',  // sky-400 for dark mode
        }
      }
    }
  }
}
```

---

## 7. SEO 最佳化

### 7.1 基礎 SEO 實作

**Meta Tags**:
- title, description, canonical
- Open Graph tags（og:title, og:image, etc.）
- Twitter Card tags
- 結構化資料（JSON-LD）

**Technical SEO**:
- 語意化 HTML（header, nav, main, article, footer）
- sitemap.xml 生成
- robots.txt 設定
- 圖片 alt 屬性

### 7.2 Vue SPA SEO 考量

**Decision**: 使用 Vue Meta 或手動 document.title 更新

**Note**: 純 SPA 對 SEO 有限制，但對於品牌官網已足夠。若未來需要更好的 SEO，可考慮遷移至 Nuxt 3 SSG。

---

## 8. 部署與環境設定

### 8.1 部署架構建議

**Frontend**: 靜態檔案部署（Vercel, Netlify, Cloudflare Pages）
**Backend**: Container 部署（Railway, Fly.io, Cloud Run）

**Rationale**:
- 前後端分離部署，各自獨立擴展
- 靜態前端利用 CDN 加速
- 後端輕量服務，低成本方案即可

### 8.2 環境變數

```bash
# Frontend (.env)
VITE_API_URL=https://api.example.com

# Backend (.env)
EMAIL_SERVICE=resend
RESEND_API_KEY=xxx
CORS_ORIGINS=https://example.com
```

---

## 9. 測試策略

### 9.1 前端測試

**Unit Tests (Vitest)**:
- Composables（useTheme, useApi）
- Utility functions
- Store actions

**Component Tests (Vitest + Vue Test Utils)**:
- 關鍵元件渲染與互動
- 表單驗證邏輯

**E2E Tests (Playwright)**:
- 關鍵使用者旅程
- 跨瀏覽器測試
- 響應式測試

### 9.2 後端測試

**Unit Tests (pytest)**:
- Service 邏輯
- Model validation

**Integration Tests (pytest + httpx)**:
- API endpoint 測試
- Content loading 測試

**Contract Tests**:
- API response schema validation

---

## 10. 研究結論

所有關鍵技術決策已完成研究，無 NEEDS CLARIFICATION 項目。技術選擇符合團隊需求與專案規模，可進入 Phase 1 設計階段。

### 關鍵決策摘要

| 項目 | 決策 | 主要理由 |
|------|------|----------|
| 前端框架 | Vue 3 + Vite | 團隊技術棧、效能、DX |
| CSS 框架 | TailwindCSS | Utility-first、響應式、深色模式支援 |
| 後端框架 | FastAPI | 高效能、自動文件、Pydantic 驗證 |
| 內容儲存 | Markdown + JSON | 簡化架構、版本控制、符合 spec 假設 |
| 主題切換 | class strategy + localStorage | 系統偏好 + 持久化 |
| 影片嵌入 | 延遲載入 iframe | 效能最佳化 |
| 郵件服務 | 第三方服務（Resend/SendGrid） | 送達率、追蹤 |
