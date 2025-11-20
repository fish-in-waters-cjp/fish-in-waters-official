import { config } from '@vue/test-utils'

// Global test configuration
config.global.stubs = {
  // Stub router-link and router-view by default
  'router-link': true,
  'router-view': true,
}

// Reset any global state between tests
beforeEach(() => {
  // Clear localStorage
  localStorage.clear()
})
