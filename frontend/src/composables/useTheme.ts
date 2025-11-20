import { computed, onMounted, watch } from 'vue'
import { useThemeStore } from '@/stores/theme'
import type { Theme } from '@/types'

export function useTheme() {
  const store = useThemeStore()

  const theme = computed(() => store.current)
  const isDark = computed(() => store.current === 'dark')

  const setTheme = (newTheme: Theme) => {
    store.setTheme(newTheme)
    applyTheme(newTheme)
  }

  const toggleTheme = () => {
    const newTheme: Theme = store.current === 'dark' ? 'light' : 'dark'
    setTheme(newTheme)
  }

  const applyTheme = (theme: Theme) => {
    if (theme === 'dark') {
      document.documentElement.classList.add('dark')
    } else {
      document.documentElement.classList.remove('dark')
    }
  }

  const detectSystemPreference = (): Theme => {
    if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
      return 'dark'
    }
    return 'light'
  }

  const initTheme = () => {
    // Check localStorage first
    const stored = localStorage.getItem('theme') as Theme | null
    if (stored) {
      store.setTheme(stored)
      applyTheme(stored)
      return
    }

    // Fall back to system preference
    const systemTheme = detectSystemPreference()
    store.setSystemPreference(systemTheme)
    store.setTheme(systemTheme)
    applyTheme(systemTheme)
  }

  // Watch for system preference changes
  onMounted(() => {
    initTheme()

    if (window.matchMedia) {
      const mediaQuery = window.matchMedia('(prefers-color-scheme: dark)')
      mediaQuery.addEventListener('change', (e) => {
        const newTheme: Theme = e.matches ? 'dark' : 'light'
        store.setSystemPreference(newTheme)

        // Only auto-apply if user hasn't manually set a preference
        if (!localStorage.getItem('theme')) {
          store.setTheme(newTheme)
          applyTheme(newTheme)
        }
      })
    }
  })

  // Watch store changes
  watch(
    () => store.current,
    (newTheme) => {
      applyTheme(newTheme)
    }
  )

  return {
    theme,
    isDark,
    setTheme,
    toggleTheme,
    initTheme,
  }
}
