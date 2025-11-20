import axios, { type AxiosInstance } from 'axios'
import type {
  ApiResponse,
  PaginatedApiResponse,
  Service,
  Portfolio,
  BlogPost,
  BlogPostSummary,
  Video,
  TeamInfo,
  SideProject,
  ProcessInfo,
  CategoryInfo,
  TagInfo,
  ContactSubmission,
  ContactSubmissionResponse,
  BlogCategory,
} from '@/types'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1'

const apiClient: AxiosInstance = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Services
export const getServices = async (): Promise<ApiResponse<Service[]>> => {
  const response = await apiClient.get<ApiResponse<Service[]>>('/services')
  return response.data
}

// Portfolio
export const getPortfolioList = async (
  featured?: boolean
): Promise<ApiResponse<Portfolio[]>> => {
  const params = featured !== undefined ? { featured } : {}
  const response = await apiClient.get<ApiResponse<Portfolio[]>>('/portfolio', { params })
  return response.data
}

export const getPortfolioById = async (id: string): Promise<ApiResponse<Portfolio>> => {
  const response = await apiClient.get<ApiResponse<Portfolio>>(`/portfolio/${id}`)
  return response.data
}

// Blog
export const getBlogPosts = async (
  category?: BlogCategory,
  tag?: string,
  page = 1,
  pageSize = 10
): Promise<PaginatedApiResponse<BlogPostSummary>> => {
  const params: Record<string, string | number> = { page, page_size: pageSize }
  if (category) params.category = category
  if (tag) params.tag = tag

  const response = await apiClient.get<PaginatedApiResponse<BlogPostSummary>>('/blog', {
    params,
  })
  return response.data
}

export const getBlogPostById = async (id: string): Promise<ApiResponse<BlogPost>> => {
  const response = await apiClient.get<ApiResponse<BlogPost>>(`/blog/${id}`)
  return response.data
}

export const getBlogCategories = async (): Promise<ApiResponse<CategoryInfo[]>> => {
  const response = await apiClient.get<ApiResponse<CategoryInfo[]>>('/blog/categories')
  return response.data
}

export const getBlogTags = async (): Promise<ApiResponse<TagInfo[]>> => {
  const response = await apiClient.get<ApiResponse<TagInfo[]>>('/blog/tags')
  return response.data
}

// Videos
export const getVideos = async (): Promise<ApiResponse<Video[]>> => {
  const response = await apiClient.get<ApiResponse<Video[]>>('/videos')
  return response.data
}

// Team
export const getTeam = async (): Promise<ApiResponse<TeamInfo>> => {
  const response = await apiClient.get<ApiResponse<TeamInfo>>('/team')
  return response.data
}

// Projects
export const getProjects = async (): Promise<ApiResponse<SideProject[]>> => {
  const response = await apiClient.get<ApiResponse<SideProject[]>>('/projects')
  return response.data
}

// Process
export const getProcess = async (): Promise<ApiResponse<ProcessInfo>> => {
  const response = await apiClient.get<ApiResponse<ProcessInfo>>('/process')
  return response.data
}

// Contact
export const submitContact = async (
  data: ContactSubmission
): Promise<ContactSubmissionResponse> => {
  const response = await apiClient.post<ContactSubmissionResponse>('/contact', data)
  return response.data
}

export default apiClient
