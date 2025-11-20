export interface ApiResponse<T> {
  success: boolean
  data?: T
  error?: string
}

export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  pageSize: number
  totalPages: number
}

export interface PaginatedApiResponse<T> {
  success: boolean
  data?: PaginatedResponse<T>
  error?: string
}
