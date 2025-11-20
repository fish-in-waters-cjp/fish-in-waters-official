export interface Service {
  id: string
  name: string
  description: string
  useCases: string[]
  valueProposition: string
  icon: string
  order: number
}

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

export type BlogCategory = 'sdd' | 'product'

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

export interface BlogPost extends BlogPostSummary {
  content: string
  updatedAt?: string
  isPublished: boolean
}

export interface Video {
  id: string
  title: string
  description: string
  thumbnail: string
  duration?: string
  publishedAt?: string
  order: number
}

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

export interface TeamInfo {
  story: string
  members: TeamMember[]
}

export interface ProcessInfo {
  steps: ProcessStep[]
  pricing: PricingInfo[]
}

export interface CategoryInfo {
  id: BlogCategory
  name: string
  count: number
}

export interface TagInfo {
  name: string
  count: number
}
