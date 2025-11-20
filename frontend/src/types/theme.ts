export type Theme = 'light' | 'dark'

export interface ThemeColors {
  primary: string
  secondary: string
  background: string
  surface: string
  text: string
  textSecondary: string
}

export interface ThemeState {
  current: Theme
  systemPreference: Theme
}
