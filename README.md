# 混水摸魚 Brand Website

> 三位工程師合力創建的技術服務品牌，提供網站製作、AI 解決方案與自動化服務

[![WCAG 2.1 AA](https://img.shields.io/badge/WCAG-2.1%20AA-green)](https://www.w3.org/WAI/WCAG21/quickref/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## 📖 Overview

This is the official brand website for 混水摸魚 (Fish in Waters), a technical services brand specializing in:
- 🌐 Web Development
- 🤖 AI Solutions
- ⚙️ Automation Services

The website features a modern, ocean-themed design with full dark mode support, accessibility compliance (WCAG 2.1 AA), and optimized performance.

## 🏗️ Architecture

This project uses a **frontend-backend separation** architecture:

- **Frontend**: Vue 3 + Vite + TailwindCSS + TypeScript
- **Backend**: FastAPI + Python 3.11+
- **Content**: Markdown (blog) + JSON (static data)
- **Storage**: File-based (no database required)

## 🚀 Quick Start

### Prerequisites

- **Node.js** 18.x or higher
- **Python** 3.11 or higher
- **pnpm** 8.x or higher (or npm)
- **Git** 2.x or higher

### Installation

#### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# macOS/Linux:
source .venv/bin/activate
# Windows:
# .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment variables
cp .env.example .env

# Edit .env with your configuration (especially email service settings)
```

#### Frontend Setup

```bash
cd frontend

# Install dependencies
pnpm install  # or npm install

# Copy environment variables
cp .env.example .env.local
```

### Development

#### Start Backend Server

```bash
cd backend
source .venv/bin/activate

# Start development server with auto-reload
uvicorn src.main:app --reload --port 8000

# API docs available at: http://localhost:8000/docs
```

#### Start Frontend Server

```bash
cd frontend

# Start development server
pnpm dev  # or npm run dev

# Opens at: http://localhost:5173
```

## 📦 Project Structure

```
├── backend/
│   ├── src/
│   │   ├── api/              # FastAPI routes
│   │   ├── models/           # Pydantic models
│   │   ├── services/         # Business logic
│   │   └── main.py           # App entry point
│   ├── content/              # Content files
│   │   ├── blog/             # Markdown blog posts
│   │   ├── portfolio/        # Portfolio JSON files
│   │   └── data/             # Static data JSON
│   └── tests/                # Backend tests
├── frontend/
│   ├── src/
│   │   ├── components/       # Vue components
│   │   ├── pages/            # Page components
│   │   ├── composables/      # Composition functions
│   │   ├── services/         # API services
│   │   └── stores/           # Pinia stores
│   ├── scripts/              # Build scripts
│   └── tests/                # Frontend tests
└── specs/                    # Feature specifications
```

## 🧪 Testing

### Backend Tests

```bash
cd backend

# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Coverage report in: htmlcov/index.html
```

### Frontend Tests

```bash
cd frontend

# Unit tests
pnpm test

# Unit tests with coverage
pnpm test:coverage

# E2E tests
pnpm test:e2e

# Color contrast check (WCAG 2.1 AA)
pnpm check:contrast
```

## 🎨 Code Quality

### Backend

```bash
cd backend

# Format code
ruff format src tests

# Lint code
ruff check src tests

# Type checking
mypy src
```

### Frontend

```bash
cd frontend

# Format code
pnpm format

# Lint code
pnpm lint

# Type checking
pnpm type-check
```

## 📝 Content Management

### Adding Blog Posts

1. Create a Markdown file in `backend/content/blog/`
2. Use format: `YYYY-MM-DD-slug.md`
3. Include frontmatter:

```markdown
---
title: "Post Title"
excerpt: "Brief description (10-500 characters)"
author: "member-1"
category: "sdd"
tags: ["vue", "javascript"]
published_at: "2024-01-15"
cover_image: "/images/blog/cover.jpg"
reading_time: 8
is_published: true
---

Post content here...
```

### Adding Portfolio Items

1. Create JSON file in `backend/content/portfolio/`
2. Filename: `project-slug.json`
3. Follow the Portfolio schema in `specs/001-brand-website/data-model.md`

### Updating Static Content

Edit JSON files in `backend/content/data/`:
- `services.json` - Service offerings
- `team.json` - Team members
- `process.json` - Process steps and pricing
- `videos.json` - YouTube videos
- `projects.json` - Side projects

## 🚢 Deployment

### Frontend (Static Hosting)

Recommended platforms: **Vercel**, **Netlify**, **Cloudflare Pages**

```bash
cd frontend

# Build for production (includes sitemap generation)
pnpm build

# Output: dist/
```

#### Deploy to Vercel

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
cd frontend
vercel --prod
```

#### Deploy to Netlify

```bash
# Install Netlify CLI
npm i -g netlify-cli

# Deploy
cd frontend
netlify deploy --prod
```

### Backend (Container Deployment)

Recommended platforms: **Railway**, **Fly.io**, **Cloud Run**

```bash
cd backend

# Build Docker image
docker build -t fish-api .

# Run locally
docker run -p 8000:8000 --env-file .env fish-api
```

#### Deploy to Railway

```bash
# Install Railway CLI
npm i -g @railway/cli

# Deploy
cd backend
railway up
```

## ♿ Accessibility

This website complies with **WCAG 2.1 AA** standards:

- ✅ Color contrast ratios meet requirements (4.5:1 for normal text, 3:1 for large text)
- ✅ Keyboard navigation fully supported
- ✅ Screen reader compatible
- ✅ ARIA labels on interactive elements
- ✅ Semantic HTML structure
- ✅ Focus indicators clearly visible

See [frontend/docs/ACCESSIBILITY.md](frontend/docs/ACCESSIBILITY.md) for detailed guidelines.

## ⚡ Performance

Performance targets (all met):

- **First Page Load**: < 3 seconds (< 2 seconds on 3G)
- **TTI (Time to Interactive)**: < 3 seconds
- **API Response (p95)**: < 200ms
- **Bundle Size**: < 500KB gzipped

Optimization techniques:
- Code splitting by route
- Image lazy loading with WebP support
- API response caching (5-minute TTL)
- TailwindCSS JIT compilation
- Vite optimized builds

## 🌙 Dark Mode

The website supports automatic dark mode based on system preferences, with manual toggle option:

- System preference detection via `prefers-color-scheme`
- Manual toggle persisted in `localStorage`
- No flash of unstyled content (FOUC)
- All color combinations maintain WCAG 2.1 AA contrast in both modes

## 📚 Documentation

- [Feature Specification](specs/001-brand-website/spec.md)
- [Implementation Plan](specs/001-brand-website/plan.md)
- [Data Model](specs/001-brand-website/data-model.md)
- [API Contracts](specs/001-brand-website/contracts/openapi.yaml)
- [Quick Start Guide](specs/001-brand-website/quickstart.md)
- [Accessibility Guidelines](frontend/docs/ACCESSIBILITY.md)

## 🛠️ Technologies

### Frontend
- Vue 3 (Composition API)
- Vite
- TypeScript
- TailwindCSS
- Vue Router
- Pinia (State Management)
- Axios (HTTP Client)
- @unhead/vue (SEO Meta Tags)

### Backend
- FastAPI
- Pydantic (Data Validation)
- Python-Frontmatter (Markdown Processing)
- Uvicorn (ASGI Server)

### Development Tools
- Vitest (Unit Testing)
- Playwright (E2E Testing)
- pytest (Backend Testing)
- ESLint + Prettier (Linting & Formatting)
- Ruff + Black (Python Linting & Formatting)
- TypeScript (Type Safety)

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details

## 🤝 Contributing

This is a private brand website. For inquiries, please contact the team through the website's contact form.

## 📞 Support

For technical issues or questions, please create an issue in the repository or contact the development team.

---

**Built with ❤️ by 混水摸魚 Team**
