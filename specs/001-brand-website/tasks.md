# 實作任務清單: 混水摸魚品牌官網

**Branch**: `001-brand-website` | **Date**: 2025-11-20
**Spec**: [spec.md](./spec.md) | **Plan**: [plan.md](./plan.md)

## 任務摘要

- **總任務數**: 89 個任務
- **Phase 1 (Setup)**: 12 個任務
- **Phase 2 (Foundational)**: 15 個任務
- **Phase 3-11 (User Stories)**: 53 個任務
- **Phase 12 (Polish)**: 9 個任務

---

## Phase 1: Setup（專案初始化）

### 目標
建立前後端專案結構、安裝依賴、設定開發環境。

- [x] T001 [P] 建立後端專案目錄結構 in backend/
- [x] T002 [P] 建立前端專案目錄結構 in frontend/
- [x] T003 建立 backend/pyproject.toml 與 requirements.txt
- [x] T004 建立 frontend/package.json 並安裝 Vue 3, Vite, TailwindCSS, Axios, Vue Router, Pinia
- [x] T005 [P] 設定 backend/.env.example 與環境變數載入 in backend/src/config.py
- [x] T006 [P] 設定 frontend/.env.example 與 Vite 環境變數
- [x] T007 [P] 設定 ESLint + Prettier in frontend/
- [x] T008 [P] 設定 Ruff + Black in backend/
- [x] T009 設定 TailwindCSS 並建立海洋主題色彩 in frontend/tailwind.config.js
- [x] T010 設定 Vitest in frontend/vite.config.ts
- [x] T011 設定 pytest in backend/pyproject.toml
- [x] T012 建立 .gitignore 包含 Node.js 與 Python 模式

---

## Phase 2: Foundational（基礎建設）

### 目標
建立所有 User Stories 共用的核心元件與服務。

### 後端基礎

- [x] T013 [P] 建立 Pydantic 基礎模型 ApiResponse, PaginatedResponse in backend/src/models/response.py
- [x] T014 [P] 建立內容模型 Service, Portfolio, BlogPost, Video, TeamMember, SideProject, ProcessStep, PricingInfo in backend/src/models/content.py
- [x] T015 [P] 建立聯絡表單模型 ContactSubmission, ContactSubmissionResponse in backend/src/models/contact.py
- [x] T016 建立 FastAPI 應用程式入口與 CORS 設定 in backend/src/main.py
- [x] T017 建立內容載入服務（JSON/Markdown 檔案讀取）in backend/src/services/content.py

### 前端基礎

- [x] T018 [P] 建立 TypeScript 型別定義 in frontend/src/types/content.ts
- [x] T019 [P] 建立 TypeScript 型別定義 in frontend/src/types/api.ts
- [x] T020 [P] 建立 TypeScript 型別定義 in frontend/src/types/contact.ts
- [x] T021 [P] 建立 TypeScript 型別定義 in frontend/src/types/theme.ts
- [x] T022 建立 Axios 實例與 API 服務層 in frontend/src/services/api.ts
- [x] T023 建立 Vue Router 設定與路由定義 in frontend/src/router/index.ts
- [x] T024 建立主題切換 composable useTheme in frontend/src/composables/useTheme.ts
- [x] T025 建立 Pinia theme store in frontend/src/stores/theme.ts
- [x] T026 [P] 建立 Layout 元件 Header in frontend/src/components/layout/Header.vue
- [x] T027 [P] 建立 Layout 元件 Footer in frontend/src/components/layout/Footer.vue

---

## Phase 3: User Story 1 - 瀏覽服務項目 (P1)

### 目標
潛在客戶可瀏覽三項核心服務（網站製作、AI、自動化）。

### 獨立測試
訪問服務頁面，確認所有三項服務都有清楚的說明與價值陳述。

### 任務

- [x] T028 [US1] 建立服務資料 JSON 檔案 in backend/content/data/services.json
- [x] T029 [US1] 實作服務 API 端點 GET /api/v1/services in backend/src/api/services.py
- [x] T030 [P] [US1] 建立服務卡片元件 ServiceCard in frontend/src/components/sections/ServiceCard.vue
- [x] T031 [US1] 建立服務介紹頁面 ServicesPage in frontend/src/pages/ServicesPage.vue
- [x] T032 [US1] 在首頁 HomePage 加入服務摘要區塊 in frontend/src/pages/HomePage.vue

---

## Phase 4: User Story 2 - 查看作品案例 (P1)

### 目標
潛在客戶可瀏覽作品案例列表與詳情。

### 獨立測試
訪問作品頁面，瀏覽至少一個完整案例，包含專案描述、技術說明與成果展示。

### 任務

- [x] T033 [US2] 建立作品案例範例資料 in backend/content/portfolio/example-project.json
- [x] T034 [US2] 實作作品 API 端點 GET /api/v1/portfolio, GET /api/v1/portfolio/{id} in backend/src/api/portfolio.py
- [x] T035 [P] [US2] 建立作品卡片元件 PortfolioCard in frontend/src/components/sections/PortfolioCard.vue
- [x] T036 [P] [US2] 建立作品詳情元件 PortfolioDetail in frontend/src/components/sections/PortfolioDetail.vue
- [x] T037 [US2] 建立作品列表頁面 PortfolioPage in frontend/src/pages/PortfolioPage.vue
- [x] T038 [US2] 建立作品詳情頁面路由與元件 PortfolioDetailPage in frontend/src/pages/PortfolioDetailPage.vue

---

## Phase 5: User Story 3 - 了解接案流程與報價 (P1)

### 目標
潛在客戶可了解合作流程與報價資訊。

### 獨立測試
訪問報價頁面，了解完整的接案流程步驟與價格範圍。

### 任務

- [x] T039 [US3] 建立接案流程與報價資料 in backend/content/data/process.json
- [x] T040 [US3] 實作流程 API 端點 GET /api/v1/process in backend/src/api/process.py
- [x] T041 [P] [US3] 建立流程步驟元件 ProcessStep in frontend/src/components/sections/ProcessStep.vue
- [x] T042 [P] [US3] 建立報價資訊元件 PricingCard in frontend/src/components/sections/PricingCard.vue
- [x] T043 [US3] 建立接案流程頁面 ProcessPage in frontend/src/pages/ProcessPage.vue

---

## Phase 6: User Story 4 - 聯繫團隊 (P1)

### 目標
訪客可透過聯絡表單提交諮詢需求。

### 獨立測試
透過聯絡頁面成功提交一筆諮詢表單，並確認送出成功。

### 任務

- [x] T044 [US4] 建立電子郵件服務 in backend/src/services/email.py
- [x] T045 [US4] 實作聯絡表單 API 端點 POST /api/v1/contact in backend/src/api/contact.py
- [x] T046 [P] [US4] 建立表單元件 ContactForm in frontend/src/components/sections/ContactForm.vue
- [x] T047 [US4] 建立聯絡頁面 ContactPage in frontend/src/pages/ContactPage.vue
- [x] T048 [US4] 實作表單驗證與錯誤處理 in frontend/src/components/sections/ContactForm.vue

---

## Phase 7: User Story 5 - 觀看 YouTube 教學影片 (P2)

### 目標
訪客可瀏覽並觀看 YouTube 教學影片。

### 獨立測試
透過影片頁面觀看嵌入的 YouTube 影片列表。

### 任務

- [ ] T049 [US5] 建立影片資料 JSON 檔案 in backend/content/data/videos.json
- [ ] T050 [US5] 實作影片 API 端點 GET /api/v1/videos in backend/src/api/videos.py
- [ ] T051 [P] [US5] 建立影片卡片元件 VideoCard（含延遲載入）in frontend/src/components/sections/VideoCard.vue
- [ ] T052 [P] [US5] 建立 YouTube 播放器元件 YouTubePlayer in frontend/src/components/sections/YouTubePlayer.vue
- [ ] T053 [US5] 建立影片頁面 VideosPage in frontend/src/pages/VideosPage.vue

---

## Phase 8: User Story 6 - 閱讀部落格文章 (P2)

### 目標
訪客可瀏覽部落格文章列表、篩選分類、閱讀全文。

### 獨立測試
透過部落格頁面瀏覽文章列表並閱讀完整文章內容。

### 任務

- [ ] T054 [US6] 建立部落格文章範例 Markdown 檔案 in backend/content/blog/
- [ ] T055 [US6] 實作 Markdown 解析服務（含 frontmatter）in backend/src/services/content.py
- [ ] T056 [US6] 實作部落格 API 端點 GET /api/v1/blog, GET /api/v1/blog/{id}, GET /api/v1/blog/categories, GET /api/v1/blog/tags in backend/src/api/blog.py
- [ ] T057 [P] [US6] 建立文章卡片元件 BlogCard in frontend/src/components/sections/BlogCard.vue
- [ ] T058 [P] [US6] 建立分類篩選元件 CategoryFilter in frontend/src/components/sections/CategoryFilter.vue
- [ ] T059 [US6] 建立部落格列表頁面 BlogPage in frontend/src/pages/BlogPage.vue
- [ ] T060 [US6] 建立文章詳情頁面 BlogPostPage in frontend/src/pages/BlogPostPage.vue
- [ ] T061 [US6] 實作 Markdown 渲染（含目錄與返回頂部）in frontend/src/pages/BlogPostPage.vue

---

## Phase 9: User Story 7 - 認識團隊 (P2)

### 目標
訪客可了解品牌故事與三位創辦人。

### 獨立測試
透過團隊頁面看到三位創辦工程師的介紹。

### 任務

- [ ] T062 [US7] 建立團隊資料 JSON 檔案 in backend/content/data/team.json
- [ ] T063 [US7] 實作團隊 API 端點 GET /api/v1/team in backend/src/api/team.py
- [ ] T064 [P] [US7] 建立團隊成員卡片元件 TeamMemberCard in frontend/src/components/sections/TeamMemberCard.vue
- [ ] T065 [US7] 建立關於我們頁面 AboutPage in frontend/src/pages/AboutPage.vue

---

## Phase 10: User Story 8 - 探索 Side Projects (P3)

### 目標
訪客可瀏覽團隊的 Side Projects。

### 獨立測試
透過 Side Projects 頁面瀏覽專案列表與說明。

### 任務

- [ ] T066 [US8] 建立 Side Projects 資料 JSON 檔案 in backend/content/data/projects.json
- [ ] T067 [US8] 實作專案 API 端點 GET /api/v1/projects in backend/src/api/projects.py
- [ ] T068 [P] [US8] 建立專案卡片元件 ProjectCard in frontend/src/components/sections/ProjectCard.vue
- [ ] T069 [US8] 建立專案頁面 ProjectsPage in frontend/src/pages/ProjectsPage.vue

---

## Phase 11: User Story 9 - 切換深色模式 (P3)

### 目標
訪客可切換淺色/深色模式，並記住偏好。

### 獨立測試
透過切換按鈕或系統偏好設定切換淺色/深色模式。

### 任務

- [ ] T070 [US9] 實作系統主題偵測 in frontend/src/composables/useTheme.ts
- [ ] T071 [US9] 實作 localStorage 主題持久化 in frontend/src/stores/theme.ts
- [ ] T072 [P] [US9] 建立主題切換按鈕元件 ThemeToggle in frontend/src/components/common/ThemeToggle.vue
- [ ] T073 [US9] 設定 TailwindCSS dark mode 類別策略 in frontend/tailwind.config.js
- [ ] T074 [US9] 在 index.html 加入主題初始化 script 避免閃爍 in frontend/index.html
- [ ] T075 [US9] 整合 ThemeToggle 至 Header in frontend/src/components/layout/Header.vue

---

## Phase 12: Polish & Cross-Cutting Concerns（最終潤飾）

### 目標
SEO 最佳化、無障礙改善、效能優化、文件更新。

### 任務

- [ ] T076 實作 SEO meta tags 與 Open Graph in frontend/src/App.vue
- [ ] T077 建立 sitemap.xml 生成腳本 in frontend/
- [ ] T078 實作 WCAG 2.1 AA 色彩對比檢查與修正 in frontend/tailwind.config.js
- [ ] T079 實作圖片 lazy loading 與 WebP 支援 in frontend/src/components/
- [ ] T080 實作 API 回應快取 in backend/src/services/content.py
- [ ] T081 [P] 建立空狀態元件（作品、文章無內容時）in frontend/src/components/common/EmptyState.vue
- [ ] T082 [P] 建立載入狀態元件 in frontend/src/components/common/LoadingSpinner.vue
- [ ] T083 建立錯誤邊界元件 in frontend/src/components/common/ErrorBoundary.vue
- [ ] T084 更新 README.md 與部署文件

---

## 依賴關係

### User Story 依賴圖

```
Phase 1 (Setup) ──► Phase 2 (Foundational)
                            │
            ┌───────────────┼───────────────┐
            ▼               ▼               ▼
    [US1] 服務      [US2] 作品      [US3] 流程
            │               │               │
            └───────────────┼───────────────┘
                            ▼
                    [US4] 聯絡表單
                            │
            ┌───────────────┼───────────────┐
            ▼               ▼               ▼
    [US5] 影片      [US6] 部落格     [US7] 團隊
            │               │               │
            └───────────────┼───────────────┘
                            ▼
                    [US8] Side Projects
                            │
                            ▼
                    [US9] 深色模式
                            │
                            ▼
                    Phase 12 (Polish)
```

### 關鍵依賴

- **US1-US4 (P1)** 可平行開發，共用 Phase 2 基礎
- **US5-US7 (P2)** 依賴 P1 完成後的導航與 Layout
- **US8-US9 (P3)** 依賴 P2 完成
- **Phase 12** 在所有 User Stories 完成後執行

---

## 平行執行範例

### Phase 1 平行任務

```bash
# 可同時執行
T001 + T002  # 前後端目錄結構
T005 + T006  # 環境變數設定
T007 + T008  # Linting 設定
```

### Phase 2 平行任務

```bash
# 後端模型可平行
T013 + T014 + T015  # Pydantic 模型

# 前端型別可平行
T018 + T019 + T020 + T021  # TypeScript 型別

# Layout 元件可平行
T026 + T027  # Header + Footer
```

### User Story 平行機會

```bash
# 同一 Story 內的元件可平行
T030  # ServiceCard
T035 + T036  # PortfolioCard + PortfolioDetail
T041 + T042  # ProcessStep + PricingCard
T057 + T058  # BlogCard + CategoryFilter
```

---

## 實作策略

### MVP 範圍（建議先完成）

1. **Phase 1**: Setup 全部完成
2. **Phase 2**: Foundational 全部完成
3. **Phase 3 (US1)**: 服務介紹頁面

MVP 完成後即可展示基本網站架構與一個完整功能。

### 增量交付順序

1. **Sprint 1**: Setup + Foundational + US1 (服務)
2. **Sprint 2**: US2 (作品) + US3 (流程) + US4 (聯絡)
3. **Sprint 3**: US5 (影片) + US6 (部落格) + US7 (團隊)
4. **Sprint 4**: US8 (Side Projects) + US9 (深色模式) + Polish

### TDD 提醒

依據 Constitution 要求，所有新功能必須遵循 Red-Green-Refactor：
- 每個 API 端點需先寫 contract test
- 每個元件需先寫 unit test（關鍵邏輯）
- 關鍵使用者旅程需有 E2E test

---

## 驗證清單

### 每個 Phase 完成後

- [ ] 所有任務已完成並標記 [X]
- [ ] 程式碼通過 lint 檢查
- [ ] 無 TypeScript/Python 型別錯誤
- [ ] 相關測試通過

### 最終驗證

- [ ] 所有 9 個 User Stories 的獨立測試通過
- [ ] 首頁載入 < 3 秒
- [ ] Bundle size < 500KB gzipped
- [ ] WCAG 2.1 AA 色彩對比通過
- [ ] 響應式設計在行動裝置正常顯示
