import { defineStore } from 'pinia'
import type { Theme } from '@/types'

interface ThemeState {
  current: Theme
  systemPreference: Theme
}

export const useThemeStore = defineStore('theme', {
  state: (): ThemeState => ({
    current: 'light',
    systemPreference: 'light',
  }),

  actions: {
    setTheme(theme: Theme) {
      this.current = theme
      localStorage.setItem('theme', theme)
    },

    setSystemPreference(theme: Theme) {
      this.systemPreference = theme
    },

    clearPreference() {
      localStorage.removeItem('theme')
      this.current = this.systemPreference
    },
  },
})
