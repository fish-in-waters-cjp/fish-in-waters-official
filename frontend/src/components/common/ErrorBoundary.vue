<template>
  <div v-if="hasError" class="min-h-screen flex items-center justify-center p-4 bg-gray-50 dark:bg-deep-900">
    <div class="max-w-md w-full bg-white dark:bg-deep-800 rounded-lg shadow-lg p-8 text-center">
      <!-- Error Icon -->
      <div class="text-6xl mb-4">⚠️</div>

      <!-- Title -->
      <h1 class="text-2xl font-bold text-deep-900 dark:text-deep-100 mb-2">
        {{ errorTitle }}
      </h1>

      <!-- Message -->
      <p class="text-deep-600 dark:text-deep-400 mb-6">
        {{ errorMessage }}
      </p>

      <!-- Error Details (only in development) -->
      <details v-if="isDev && errorDetails" class="text-left mb-6">
        <summary class="cursor-pointer text-sm text-deep-500 dark:text-deep-400 hover:text-ocean-600 dark:hover:text-ocean-400">
          Show error details
        </summary>
        <pre class="mt-2 p-4 bg-gray-100 dark:bg-deep-900 rounded text-xs overflow-auto max-h-48">{{ errorDetails }}</pre>
      </details>

      <!-- Actions -->
      <div class="flex gap-4 justify-center">
        <button
          @click="reload"
          class="px-6 py-2 bg-ocean-600 text-white rounded-lg hover:bg-ocean-700 transition-colors dark:bg-ocean-400 dark:text-deep-900"
        >
          Reload Page
        </button>
        <button
          @click="goHome"
          class="px-6 py-2 border-2 border-ocean-600 text-ocean-600 rounded-lg hover:bg-ocean-50 transition-colors dark:border-ocean-400 dark:text-ocean-400 dark:hover:bg-deep-700"
        >
          Go Home
        </button>
      </div>
    </div>
  </div>
  <slot v-else />
</template>

<script setup lang="ts">
  import { ref, onErrorCaptured } from 'vue'
  import { useRouter } from 'vue-router'

  const router = useRouter()
  const hasError = ref(false)
  const errorTitle = ref('Something went wrong')
  const errorMessage = ref('We apologize for the inconvenience. Please try again.')
  const errorDetails = ref('')
  const isDev = import.meta.env.DEV

  onErrorCaptured((err, instance, info) => {
    hasError.value = true
    errorDetails.value = `${err.message}\n\nComponent: ${instance?.$options.name || 'Unknown'}\nInfo: ${info}\n\nStack:\n${err.stack}`

    // Log to console in development
    if (isDev) {
      console.error('Error caught by ErrorBoundary:', err)
      console.error('Component instance:', instance)
      console.error('Error info:', info)
    }

    // Prevent error from propagating
    return false
  })

  function reload() {
    window.location.reload()
  }

  function goHome() {
    hasError.value = false
    router.push('/')
  }
</script>
