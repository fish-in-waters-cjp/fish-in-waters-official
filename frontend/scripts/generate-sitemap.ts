/**
 * Sitemap.xml generation script
 * Generates a sitemap.xml file for SEO purposes
 * Run with: pnpm tsx scripts/generate-sitemap.ts
 */

import { writeFileSync } from 'fs'
import { resolve, dirname } from 'path'
import { fileURLToPath } from 'url'

const __filename = fileURLToPath(import.meta.url)
const __dirname = dirname(__filename)

const siteUrl = process.env.VITE_SITE_URL || 'https://fish-in-waters.com'

interface SitemapUrl {
  loc: string
  lastmod?: string
  changefreq?: 'always' | 'hourly' | 'daily' | 'weekly' | 'monthly' | 'yearly' | 'never'
  priority?: number
}

const staticPages: SitemapUrl[] = [
  {
    loc: '/',
    changefreq: 'weekly',
    priority: 1.0,
  },
  {
    loc: '/services',
    changefreq: 'monthly',
    priority: 0.9,
  },
  {
    loc: '/portfolio',
    changefreq: 'weekly',
    priority: 0.9,
  },
  {
    loc: '/process',
    changefreq: 'monthly',
    priority: 0.8,
  },
  {
    loc: '/contact',
    changefreq: 'monthly',
    priority: 0.8,
  },
  {
    loc: '/videos',
    changefreq: 'weekly',
    priority: 0.7,
  },
  {
    loc: '/blog',
    changefreq: 'weekly',
    priority: 0.9,
  },
  {
    loc: '/about',
    changefreq: 'monthly',
    priority: 0.7,
  },
  {
    loc: '/projects',
    changefreq: 'monthly',
    priority: 0.6,
  },
]

function generateSitemap(urls: SitemapUrl[]): string {
  const today = new Date().toISOString().split('T')[0]

  const urlTags = urls
    .map(
      (url) => `
  <url>
    <loc>${siteUrl}${url.loc}</loc>
    ${url.lastmod ? `<lastmod>${url.lastmod}</lastmod>` : `<lastmod>${today}</lastmod>`}
    ${url.changefreq ? `<changefreq>${url.changefreq}</changefreq>` : ''}
    ${url.priority !== undefined ? `<priority>${url.priority}</priority>` : ''}
  </url>`
    )
    .join('')

  return `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urlTags}
</urlset>
`
}

function main() {
  const sitemap = generateSitemap(staticPages)
  const outputPath = resolve(__dirname, '../public/sitemap.xml')

  writeFileSync(outputPath, sitemap, 'utf-8')
  console.log(`✅ Sitemap generated successfully at: ${outputPath}`)
  console.log(`📊 Total URLs: ${staticPages.length}`)
  console.log(`🔗 Site URL: ${siteUrl}`)
}

main()
