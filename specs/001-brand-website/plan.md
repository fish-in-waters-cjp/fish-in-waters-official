# Implementation Plan: 混水摸魚品牌官網

**Branch**: `001-brand-website` | **Date**: 2025-11-20 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-brand-website/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

建立混水摸魚品牌官網，一個提供網站製作、AI 解決方案與自動化服務的技術品牌網站。採用 Vue 3 + Vite 前端搭配 FastAPI 後端架構，使用 TailwindCSS 實現海洋視覺風格的響應式設計，支援淺色/深色模式切換。網站包含服務介紹、作品案例、接案流程、部落格、YouTube 影片、團隊介紹與聯絡表單等功能。

## Technical Context

**Language/Version**: Python 3.11+ (後端), TypeScript/JavaScript (前端)
**Primary Dependencies**:
- 前端: Vue 3, Vite, TailwindCSS, Axios, Vue Router, Pinia
- 後端: FastAPI, Pydantic, uvicorn
**Storage**: Markdown 檔案（部落格文章）, JSON 檔案（靜態內容）, 電子郵件服務（聯絡表單）
**Testing**: pytest (後端), Vitest (前端), Playwright (E2E)
**Target Platform**: 現代網頁瀏覽器（Chrome, Firefox, Safari, Edge 最新兩版）, 響應式支援行動裝置
**Project Type**: web（前後端分離）
**Performance Goals**:
- 首頁載入 < 3 秒（3G 網路 < 2 秒）
- TTI < 3 秒
- API 回應 p95 < 200ms
**Constraints**:
- Bundle size < 500KB gzipped
- WCAG 2.1 AA 無障礙標準
- 支援 HTTPS
**Scale/Scope**: 小型品牌官網，預估 8-10 頁面，初期 3-5 個作品案例，部落格文章 < 100 篇

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Pre-Design Evaluation

| Principle | Requirement | Status | Notes |
|-----------|-------------|--------|-------|
| I. Code Quality | Type Safety, SOLID, Error Handling | ✅ PASS | TypeScript + Pydantic 提供型別安全；Vue Composition API 支援 SOLID |
| II. Testing Discipline | TDD, Coverage ≥ 80%, Contract Tests | ✅ PASS | pytest + Vitest + Playwright 完整測試架構 |
| III. UX Consistency | Feedback, Error Messages, Loading States, WCAG 2.1 AA | ✅ PASS | TailwindCSS + Vue 支援響應式與無障礙；spec 已定義 loading/error 處理 |
| IV. Performance | Page Load < 2s, TTI < 3s, API p95 < 200ms | ✅ PASS | Vite 最佳化 bundle；FastAPI 高效能；已設定明確目標 |
| V. Documentation Language | Traditional Chinese | ✅ PASS | 所有規格文件使用繁體中文 |

### Technical Standards Compliance

| Standard | Requirement | Status | Notes |
|----------|-------------|--------|-------|
| Code Style | Linting zero warnings, automated formatting | ✅ PASS | ESLint + Prettier (前端), Ruff + Black (後端) |
| Python Style | PEP 8 compliance | ✅ PASS | Ruff/Black 強制 PEP 8 |
| Dependency Management | Minimal dependencies, security scan, lock files | ✅ PASS | 核心依賴已列出，無過度依賴 |
| Git Workflow | Conventional commits, PRs required | ✅ PASS | 現有工作流程符合 |

**Pre-Design Gate**: ✅ **PASSED** - 無違規項目，可進入 Phase 0

### Post-Design Evaluation

| Principle | Requirement | Status | Notes |
|-----------|-------------|--------|-------|
| I. Code Quality | Type Safety, SOLID, Error Handling | ✅ PASS | 資料模型使用 Pydantic + TypeScript 定義；API 合約明確；錯誤處理已定義 |
| II. Testing Discipline | TDD, Contract Tests | ✅ PASS | quickstart.md 定義測試策略；OpenAPI 合約支援自動化測試 |
| III. UX Consistency | Feedback, Loading, Accessibility | ✅ PASS | research.md 已定義 UX 模式；WCAG 2.1 AA 色彩對比要求已納入 |
| IV. Performance | Page Load < 2s, TTI < 3s | ✅ PASS | research.md 已定義效能最佳化策略；延遲載入 YouTube 影片 |
| V. Documentation Language | Traditional Chinese | ✅ PASS | 所有規格文件（spec, plan, research, data-model, quickstart）皆使用繁體中文 |

**Post-Design Gate**: ✅ **PASSED** - 設計階段完成，無違規項目

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/           # Pydantic models for data validation
│   │   ├── contact.py    # 聯絡表單資料模型
│   │   └── content.py    # 內容資料模型（文章、作品等）
│   ├── services/         # Business logic services
│   │   ├── email.py      # 電子郵件發送服務
│   │   ├── content.py    # 內容載入服務（Markdown/JSON）
│   │   └── youtube.py    # YouTube API 整合
│   ├── api/              # FastAPI routes
│   │   ├── contact.py    # 聯絡表單 API
│   │   ├── blog.py       # 部落格文章 API
│   │   ├── portfolio.py  # 作品案例 API
│   │   └── videos.py     # YouTube 影片 API
│   └── main.py           # FastAPI application entry
├── tests/
│   ├── contract/         # API contract tests
│   ├── integration/      # Service integration tests
│   └── unit/             # Unit tests
├── content/              # Static content files
│   ├── blog/             # Markdown blog posts
│   ├── portfolio/        # Portfolio JSON/Markdown
│   └── data/             # JSON data files (services, team, etc.)
├── pyproject.toml
└── requirements.txt

frontend/
├── src/
│   ├── components/       # Reusable Vue components
│   │   ├── common/       # 共用元件（Button, Card, Modal）
│   │   ├── layout/       # 版面元件（Header, Footer, Nav）
│   │   └── sections/     # 頁面區塊元件
│   ├── pages/            # Page components (Vue Router views)
│   │   ├── HomePage.vue
│   │   ├── ServicesPage.vue
│   │   ├── PortfolioPage.vue
│   │   ├── ProcessPage.vue
│   │   ├── ContactPage.vue
│   │   ├── VideosPage.vue
│   │   ├── BlogPage.vue
│   │   ├── AboutPage.vue
│   │   └── ProjectsPage.vue
│   ├── composables/      # Vue composition functions
│   │   ├── useTheme.ts   # 主題切換邏輯
│   │   └── useApi.ts     # API 呼叫封裝
│   ├── services/         # API service layer (Axios)
│   │   └── api.ts        # Axios instance & API calls
│   ├── stores/           # Pinia stores
│   │   ├── theme.ts      # 主題狀態
│   │   └── content.ts    # 內容快取
│   ├── styles/           # TailwindCSS & global styles
│   │   └── main.css      # Tailwind imports & custom styles
│   ├── router/           # Vue Router configuration
│   │   └── index.ts
│   ├── App.vue
│   └── main.ts
├── tests/
│   ├── unit/             # Vitest unit tests
│   ├── e2e/              # Playwright E2E tests
│   └── setup.ts
├── public/               # Static assets
│   └── images/
├── index.html
├── vite.config.ts
├── tailwind.config.js
├── tsconfig.json
└── package.json
```

**Structure Decision**: 採用 Web Application 架構（Option 2），前後端分離。前端使用 Vue 3 + Vite + TailwindCSS，後端使用 FastAPI。內容管理採用檔案式儲存（Markdown + JSON），避免資料庫複雜度，符合 spec 假設的「靜態或半靜態架構」。

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

*無違規項目需要追蹤。*
