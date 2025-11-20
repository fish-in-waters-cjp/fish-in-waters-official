export interface ContactSubmission {
  name: string
  email: string
  company?: string
  message: string
}

export interface ContactSubmissionResponse {
  success: boolean
  message: string
}
