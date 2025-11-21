import { useHead } from '@unhead/vue'

export interface SEOMetadata {
  title: string
  description: string
  image?: string
  url?: string
  type?: 'website' | 'article'
  author?: string
  publishedTime?: string
  modifiedTime?: string
  tags?: string[]
}

export function useSEO(metadata: SEOMetadata) {
  const siteName = '混水摸魚'
  const siteUrl = import.meta.env.VITE_SITE_URL || 'https://fish-in-waters.com'
  const defaultImage = `${siteUrl}/images/og-default.jpg`

  const fullTitle = metadata.title ? `${metadata.title} | ${siteName}` : siteName
  const url = metadata.url || siteUrl
  const image = metadata.image || defaultImage
  const type = metadata.type || 'website'

  useHead({
    title: fullTitle,
    meta: [
      // Basic meta tags
      {
        name: 'description',
        content: metadata.description,
      },
      {
        name: 'keywords',
        content: metadata.tags?.join(', ') || '',
      },
      // Open Graph
      {
        property: 'og:title',
        content: fullTitle,
      },
      {
        property: 'og:description',
        content: metadata.description,
      },
      {
        property: 'og:type',
        content: type,
      },
      {
        property: 'og:url',
        content: url,
      },
      {
        property: 'og:image',
        content: image,
      },
      {
        property: 'og:site_name',
        content: siteName,
      },
      {
        property: 'og:locale',
        content: 'zh_TW',
      },
      // Twitter Card
      {
        name: 'twitter:card',
        content: 'summary_large_image',
      },
      {
        name: 'twitter:title',
        content: fullTitle,
      },
      {
        name: 'twitter:description',
        content: metadata.description,
      },
      {
        name: 'twitter:image',
        content: image,
      },
      // Article specific meta tags
      ...(type === 'article' && metadata.author
        ? [
            {
              property: 'article:author',
              content: metadata.author,
            },
          ]
        : []),
      ...(type === 'article' && metadata.publishedTime
        ? [
            {
              property: 'article:published_time',
              content: metadata.publishedTime,
            },
          ]
        : []),
      ...(type === 'article' && metadata.modifiedTime
        ? [
            {
              property: 'article:modified_time',
              content: metadata.modifiedTime,
            },
          ]
        : []),
      ...(type === 'article' && metadata.tags
        ? metadata.tags.map((tag) => ({
            property: 'article:tag',
            content: tag,
          }))
        : []),
    ],
    link: [
      {
        rel: 'canonical',
        href: url,
      },
    ],
  })
}
