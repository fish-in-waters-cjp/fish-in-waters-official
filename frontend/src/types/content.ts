export interface Service {
  id: string
  name: string
  description: string
  use_cases: string[]
  value_proposition: string
  icon: string
  order: number
}

export interface PortfolioTestimonial {
  quote: string
  author: string
  position?: string
}

export interface Portfolio {
  id: string
  title: string
  category?: string
  client?: string
  description: string
  technologies: string[]
  highlights: string[]
  challenges: string
  solutions: string
  results: string
  images: string[]
  thumbnail?: string
  featured: boolean
  testimonial?: PortfolioTestimonial
  year?: number
  project_url?: string
  order?: number
}

export type BlogCategory = string

export interface BlogPostSummary {
  id: string
  title: string
  excerpt: string
  author: string
  category: BlogCategory
  tags: string[]
  published_at: string
  cover_image?: string
  reading_time: number
}

export interface BlogPost extends BlogPostSummary {
  content: string
  updated_at?: string
  is_published: boolean
}

export interface Video {
  id: string
  title: string
  description: string
  youtubeId: string
  duration?: string
  publishedAt: string
  category?: string
  tags: string[]
  thumbnail: string
  order: number
}

export interface TeamMember {
  id?: string
  name: string
  role: string
  bio: string
  skills: string[]
  avatar: string
  github?: string
  linkedin?: string
  order: number
}

export interface SideProject {
  id?: string
  name: string
  description: string
  tech_stack: string[]
  github_url?: string | null
  demo_url?: string | null
  status: 'active' | 'maintenance' | 'completed' | 'archived' | string
  thumbnail?: string
  order: number
}

export interface ProcessStep {
  id?: string
  title: string
  description: string
  duration?: string
  details: string[]
  icon?: string
  order: number
}

export interface PricingInfo {
  name: string
  basePrice: string
  description: string
  features: string[]
  priceRange: string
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
