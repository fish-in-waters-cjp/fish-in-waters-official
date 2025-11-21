# Deployment Guide

This document provides detailed deployment instructions for the 混水摸魚 brand website.

## Table of Contents

- [Overview](#overview)
- [Environment Variables](#environment-variables)
- [Frontend Deployment](#frontend-deployment)
- [Backend Deployment](#backend-deployment)
- [Domain Configuration](#domain-configuration)
- [Monitoring](#monitoring)
- [Troubleshooting](#troubleshooting)

## Overview

The website uses a frontend-backend separation architecture:

- **Frontend**: Static site deployed to CDN (Vercel/Netlify/Cloudflare Pages)
- **Backend**: API server deployed as container (Railway/Fly.io/Cloud Run)

## Environment Variables

### Frontend (.env.local)

```bash
# API endpoint (update with your backend URL)
VITE_API_URL=https://api.yourdomain.com/api/v1

# Site configuration
VITE_SITE_NAME=混水摸魚
VITE_SITE_URL=https://yourdomain.com
```

### Backend (.env)

```bash
# Application
APP_ENV=production
DEBUG=false

# CORS (update with your frontend URL)
CORS_ORIGINS=https://yourdomain.com

# Email Service (choose one)
EMAIL_SERVICE=resend  # or smtp, sendgrid

# Resend Configuration (if using Resend)
RESEND_API_KEY=re_xxxxxxxxxxxxx

# SMTP Configuration (if using SMTP)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM=noreply@yourdomain.com

# Contact form recipient
CONTACT_EMAIL=team@yourdomain.com
```

## Frontend Deployment

### Option 1: Vercel (Recommended)

#### Using Vercel CLI

```bash
# Install Vercel CLI
npm i -g vercel

# Login to Vercel
vercel login

# Navigate to frontend directory
cd frontend

# Deploy to production
vercel --prod
```

#### Using Git Integration

1. Push your code to GitHub/GitLab/Bitbucket
2. Go to [Vercel Dashboard](https://vercel.com)
3. Click "Import Project"
4. Select your repository
5. Configure:
   - **Framework Preset**: Vite
   - **Root Directory**: `frontend`
   - **Build Command**: `pnpm build` or `npm run build`
   - **Output Directory**: `dist`
   - **Install Command**: `pnpm install` or `npm install`
6. Add environment variables:
   - `VITE_API_URL`
   - `VITE_SITE_NAME`
   - `VITE_SITE_URL`
7. Click "Deploy"

#### Custom Domain

1. Go to Project Settings → Domains
2. Add your custom domain
3. Update DNS records as instructed

### Option 2: Netlify

#### Using Netlify CLI

```bash
# Install Netlify CLI
npm i -g netlify-cli

# Login to Netlify
netlify login

# Navigate to frontend directory
cd frontend

# Deploy to production
netlify deploy --prod
```

#### Using Git Integration

1. Push your code to GitHub/GitLab/Bitbucket
2. Go to [Netlify Dashboard](https://app.netlify.com)
3. Click "Add new site" → "Import an existing project"
4. Select your repository
5. Configure:
   - **Base directory**: `frontend`
   - **Build command**: `pnpm build` or `npm run build`
   - **Publish directory**: `frontend/dist`
6. Add environment variables:
   - `VITE_API_URL`
   - `VITE_SITE_NAME`
   - `VITE_SITE_URL`
7. Click "Deploy site"

#### Custom Domain

1. Go to Site settings → Domain management
2. Add custom domain
3. Configure DNS records as instructed

### Option 3: Cloudflare Pages

1. Push your code to GitHub/GitLab
2. Go to [Cloudflare Dashboard](https://dash.cloudflare.com)
3. Navigate to Pages
4. Click "Create a project"
5. Connect to Git repository
6. Configure:
   - **Production branch**: `main` or `001-brand-website`
   - **Build command**: `pnpm build` or `npm run build`
   - **Build output directory**: `dist`
   - **Root directory**: `frontend`
7. Add environment variables
8. Click "Save and Deploy"

## Backend Deployment

### Option 1: Railway (Recommended)

#### Using Railway CLI

```bash
# Install Railway CLI
npm i -g @railway/cli

# Login to Railway
railway login

# Navigate to backend directory
cd backend

# Initialize Railway project
railway init

# Deploy
railway up

# Add environment variables
railway variables set APP_ENV=production
railway variables set DEBUG=false
railway variables set CORS_ORIGINS=https://yourdomain.com
railway variables set EMAIL_SERVICE=resend
railway variables set RESEND_API_KEY=re_xxxxxxxxxxxxx
railway variables set CONTACT_EMAIL=team@yourdomain.com
```

#### Using Railway Dashboard

1. Go to [Railway Dashboard](https://railway.app)
2. Click "New Project"
3. Select "Deploy from GitHub repo"
4. Configure:
   - **Root Directory**: `backend`
   - **Start Command**: `uvicorn src.main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables (see Backend .env section)
6. Deploy

### Option 2: Fly.io

```bash
# Install Fly CLI
curl -L https://fly.io/install.sh | sh

# Login to Fly
fly auth login

# Navigate to backend directory
cd backend

# Create Dockerfile (if not exists)
cat > Dockerfile << 'EOF'
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
EOF

# Launch app
fly launch

# Set environment variables
fly secrets set APP_ENV=production
fly secrets set DEBUG=false
fly secrets set CORS_ORIGINS=https://yourdomain.com
fly secrets set EMAIL_SERVICE=resend
fly secrets set RESEND_API_KEY=re_xxxxxxxxxxxxx
fly secrets set CONTACT_EMAIL=team@yourdomain.com

# Deploy
fly deploy
```

### Option 3: Google Cloud Run

```bash
# Authenticate with Google Cloud
gcloud auth login

# Set project
gcloud config set project YOUR_PROJECT_ID

# Build and push Docker image
cd backend
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/fish-api

# Deploy to Cloud Run
gcloud run deploy fish-api \
  --image gcr.io/YOUR_PROJECT_ID/fish-api \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars APP_ENV=production,DEBUG=false,CORS_ORIGINS=https://yourdomain.com \
  --set-secrets EMAIL_SERVICE=resend,RESEND_API_KEY=re_xxxxxxxxxxxxx,CONTACT_EMAIL=team@yourdomain.com
```

## Domain Configuration

### Frontend Domain

1. Point your domain to the hosting provider:
   - **Vercel**: CNAME to `cname.vercel-dns.com`
   - **Netlify**: CNAME to `<sitename>.netlify.app`
   - **Cloudflare Pages**: Follow Cloudflare DNS instructions

2. Update SSL/TLS:
   - Most providers auto-provision SSL certificates
   - Ensure HTTPS is enforced

### Backend Domain (API)

1. Configure custom domain for your backend service:
   - **Railway**: Add custom domain in project settings
   - **Fly.io**: `fly certs add api.yourdomain.com`
   - **Cloud Run**: Map custom domain in Cloud Console

2. Update CORS_ORIGINS:
   - Add your frontend domain to CORS_ORIGINS environment variable

## Post-Deployment Checklist

### Frontend

- [ ] Custom domain configured and SSL working
- [ ] Environment variables set correctly
- [ ] API connection working (`VITE_API_URL` points to backend)
- [ ] Sitemap.xml accessible at `/sitemap.xml`
- [ ] robots.txt accessible at `/robots.txt`
- [ ] Dark mode toggle working
- [ ] All pages load correctly
- [ ] Images loading correctly
- [ ] SEO meta tags present (check with browser dev tools)

### Backend

- [ ] Custom domain configured (optional)
- [ ] Environment variables set correctly
- [ ] CORS origins include frontend domain
- [ ] Email service configured and working
- [ ] Test contact form submission
- [ ] API docs accessible at `/docs`
- [ ] Health check endpoint working
- [ ] All content files present in `content/` directory

### Testing

```bash
# Test backend health
curl https://api.yourdomain.com/health

# Test frontend
curl https://yourdomain.com

# Test API from frontend
# Visit https://yourdomain.com and check browser console for errors

# Test contact form
# Submit a test message through the contact page
```

## Monitoring

### Frontend Monitoring

- **Vercel Analytics**: Automatic with Vercel deployment
- **Google Analytics**: Add tracking code to `index.html`
- **Sentry**: For error tracking

### Backend Monitoring

- **Logs**: Check platform-specific logs
  - Railway: `railway logs`
  - Fly.io: `fly logs`
  - Cloud Run: Google Cloud Console

- **Uptime Monitoring**: Use services like:
  - UptimeRobot
  - Better Uptime
  - Pingdom

### Performance Monitoring

- **Lighthouse**: Run periodic Lighthouse audits
- **WebPageTest**: Test page load performance
- **GTmetrix**: Comprehensive performance analysis

## Troubleshooting

### Frontend Issues

#### Build Fails

```bash
# Clear cache and rebuild
pnpm store prune
rm -rf node_modules
pnpm install
pnpm build
```

#### API Connection Error

- Verify `VITE_API_URL` is correct
- Check CORS settings on backend
- Inspect browser console for error details

#### Missing Environment Variables

- Ensure all `VITE_*` variables are set in deployment platform
- Variables must be set before build time (not runtime)

### Backend Issues

#### Email Not Sending

- Verify email service credentials
- Check email service logs
- Test with a simple email service endpoint

#### CORS Errors

- Ensure `CORS_ORIGINS` includes frontend URL (with https://)
- No trailing slash in URL
- Verify FastAPI CORS middleware is configured

#### Content Not Loading

- Verify `content/` directory is deployed
- Check file permissions
- Review logs for file read errors

## Rollback Procedure

### Vercel

```bash
# List deployments
vercel ls

# Promote previous deployment to production
vercel promote [deployment-url]
```

### Railway

```bash
# Rollback to previous deployment
railway rollback
```

### Fly.io

```bash
# List releases
fly releases

# Rollback to specific version
fly releases rollback <version>
```

## Continuous Deployment

### GitHub Actions Example

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy

on:
  push:
    branches: [main, 001-brand-website]

jobs:
  deploy-frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: '18'
      - name: Install pnpm
        run: npm install -g pnpm
      - name: Install dependencies
        run: cd frontend && pnpm install
      - name: Build
        run: cd frontend && pnpm build
        env:
          VITE_API_URL: ${{ secrets.VITE_API_URL }}
          VITE_SITE_URL: ${{ secrets.VITE_SITE_URL }}
      - name: Deploy to Vercel
        uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.VERCEL_ORG_ID }}
          vercel-project-id: ${{ secrets.VERCEL_PROJECT_ID }}
          working-directory: ./frontend

  deploy-backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Deploy to Railway
        uses: bervProject/railway-deploy@main
        with:
          railway_token: ${{ secrets.RAILWAY_TOKEN }}
          service: backend
```

## Security Considerations

1. **Environment Variables**: Never commit `.env` files
2. **API Keys**: Use secrets management (GitHub Secrets, Railway Variables, etc.)
3. **HTTPS**: Ensure all traffic is encrypted
4. **CORS**: Restrict to specific origins, not `*`
5. **Rate Limiting**: Consider adding rate limiting to API endpoints
6. **Input Validation**: Backend validates all input via Pydantic

---

For additional support, refer to the main [README.md](README.md) or contact the development team.
