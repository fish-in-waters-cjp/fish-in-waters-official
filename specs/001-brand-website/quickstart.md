# 快速開始指南: 混水摸魚品牌官網

**Branch**: `001-brand-website` | **Date**: 2025-11-20

## 系統需求

### 必要軟體

- **Node.js**: 18.x 或更高版本
- **Python**: 3.11 或更高版本
- **pnpm**: 8.x 或更高版本（推薦）或 npm
- **Git**: 2.x 或更高版本

### 建議工具

- **VS Code** 搭配以下擴充套件：
  - Vue - Official
  - Tailwind CSS IntelliSense
  - ESLint
  - Prettier
  - Python
  - Ruff

---

## 專案設定

### 1. 複製專案

```bash
git clone <repository-url>
cd fish-in-waters-official
git checkout 001-brand-website
```

### 2. 後端設定

```bash
# 進入後端目錄
cd backend

# 建立虛擬環境
python -m venv .venv

# 啟用虛擬環境
# macOS/Linux:
source .venv/bin/activate
# Windows:
# .venv\Scripts\activate

# 安裝依賴
pip install -r requirements.txt

# 複製環境變數範本
cp .env.example .env

# 編輯 .env 設定（特別是郵件服務）
```

### 3. 前端設定

```bash
# 進入前端目錄（從專案根目錄）
cd frontend

# 安裝依賴
pnpm install
# 或使用 npm:
# npm install

# 複製環境變數範本
cp .env.example .env.local
```

---

## 開發伺服器

### 啟動後端

```bash
cd backend
source .venv/bin/activate  # 確保虛擬環境已啟用

# 開發模式（自動重載）
uvicorn src.main:app --reload --port 8000

# API 文件：http://localhost:8000/docs
```

### 啟動前端

```bash
cd frontend

# 開發模式
pnpm dev
# 或
# npm run dev

# 預設開啟：http://localhost:5173
```

### 同時啟動（推薦）

可使用 `concurrently` 或分開的終端視窗同時執行前後端。

---

## 環境變數

### 後端 (`backend/.env`)

```bash
# 應用程式設定
APP_ENV=development
DEBUG=true

# CORS 設定
CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173

# 郵件服務（選擇其一）
EMAIL_SERVICE=smtp  # 或 resend, sendgrid

# SMTP 設定（如果使用 SMTP）
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM=noreply@example.com

# Resend 設定（如果使用 Resend）
# RESEND_API_KEY=re_xxxx

# 收件人（聯絡表單通知）
CONTACT_EMAIL=team@example.com
```

### 前端 (`frontend/.env.local`)

```bash
# API 端點
VITE_API_URL=http://localhost:8000/api/v1

# 網站設定
VITE_SITE_NAME=混水摸魚
VITE_SITE_URL=http://localhost:5173
```

---

## 專案結構

```
fish-in-waters-official/
├── backend/
│   ├── src/
│   │   ├── api/          # FastAPI 路由
│   │   ├── models/       # Pydantic 模型
│   │   ├── services/     # 業務邏輯
│   │   └── main.py       # 應用程式入口
│   ├── content/          # 內容檔案
│   │   ├── blog/         # Markdown 文章
│   │   ├── portfolio/    # 作品 JSON
│   │   └── data/         # 靜態資料 JSON
│   └── tests/
├── frontend/
│   ├── src/
│   │   ├── components/   # Vue 元件
│   │   ├── pages/        # 頁面元件
│   │   ├── composables/  # Composition functions
│   │   ├── services/     # API 服務
│   │   ├── stores/       # Pinia stores
│   │   └── styles/       # TailwindCSS
│   └── tests/
└── specs/                # 規格文件
```

---

## 常用指令

### 後端

```bash
# 執行測試
pytest

# 執行測試並顯示覆蓋率
pytest --cov=src --cov-report=html

# 程式碼格式化
ruff format src tests

# 程式碼檢查
ruff check src tests

# 型別檢查
mypy src
```

### 前端

```bash
# 執行單元測試
pnpm test

# 執行 E2E 測試
pnpm test:e2e

# 程式碼格式化
pnpm format

# 程式碼檢查
pnpm lint

# 型別檢查
pnpm type-check

# 建置生產版本
pnpm build

# 預覽生產版本
pnpm preview
```

---

## 內容管理

### 新增部落格文章

1. 在 `backend/content/blog/` 建立新的 Markdown 檔案
2. 檔名格式：`YYYY-MM-DD-slug.md`
3. 包含 frontmatter：

```markdown
---
title: "文章標題"
excerpt: "文章摘要（10-500 字）"
author: "member-1"
category: "sdd"
tags: ["tag1", "tag2"]
published_at: "2024-01-15"
cover_image: "/images/blog/cover.jpg"
reading_time: 8
is_published: true
---

文章內容...
```

### 新增作品案例

1. 在 `backend/content/portfolio/` 建立新的 JSON 檔案
2. 檔名：`project-slug.json`
3. 參考 `data-model.md` 中的 Portfolio schema

### 更新靜態資料

編輯 `backend/content/data/` 下的 JSON 檔案：
- `services.json` - 服務項目
- `team.json` - 團隊成員
- `process.json` - 接案流程與報價
- `videos.json` - YouTube 影片
- `projects.json` - Side Projects

---

## 測試

### TDD 工作流程

依照 constitution 要求，所有新功能必須遵循 Red-Green-Refactor：

1. **RED**: 先寫失敗的測試
2. **GREEN**: 寫最少程式碼讓測試通過
3. **REFACTOR**: 重構並保持測試通過

### 測試類型

- **Contract Tests**: API 回應 schema 驗證
- **Integration Tests**: 跨元件互動測試
- **Unit Tests**: 商業邏輯與邊界案例
- **E2E Tests**: 關鍵使用者旅程

### 覆蓋率目標

- 新程式碼：≥ 80%
- 關鍵路徑：100%

---

## 部署

### 前端部署（Vercel/Netlify）

```bash
cd frontend
pnpm build
# 輸出在 dist/ 目錄
```

### 後端部署（Docker）

```bash
cd backend
docker build -t fish-api .
docker run -p 8000:8000 --env-file .env fish-api
```

---

## 疑難排解

### 常見問題

**Q: 前端無法連接後端 API**
- 確認後端伺服器正在執行
- 檢查 `VITE_API_URL` 是否正確
- 確認 CORS 設定包含前端 URL

**Q: 郵件發送失敗**
- 確認郵件服務設定正確
- 檢查 API key 或 SMTP 憑證
- 查看後端 log 取得詳細錯誤

**Q: 主題切換後刷新頁面會閃爍**
- 確保在 `index.html` 的 `<head>` 中加入主題初始化 script
- 檢查 localStorage 是否正確儲存主題偏好

**Q: TailwindCSS 樣式未生效**
- 確認 `tailwind.config.js` 的 content 路徑正確
- 重新啟動開發伺服器

---

## 相關文件

- [功能規格](./spec.md)
- [技術研究](./research.md)
- [資料模型](./data-model.md)
- [API 合約](./contracts/openapi.yaml)
- [實作計畫](./plan.md)
