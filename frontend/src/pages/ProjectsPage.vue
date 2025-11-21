<script setup lang="ts">
  import { ref, onMounted } from 'vue'
  import { getProjects } from '@/services/api'
  import type { SideProject } from '@/types'
  import Header from '@/components/layout/Header.vue'
  import Footer from '@/components/layout/Footer.vue'
  import ProjectCard from '@/components/sections/ProjectCard.vue'

  const projects = ref<SideProject[]>([])
  const loading = ref(true)
  const error = ref<string | null>(null)

  const loadProjects = async () => {
    try {
      loading.value = true
      error.value = null
      const response = await getProjects()
      if (response.success && response.data) {
        projects.value = response.data
      } else {
        error.value = response.error || '無法載入專案資料'
      }
    } catch (err) {
      error.value = '載入專案時發生錯誤'
      console.error('Error loading projects:', err)
    } finally {
      loading.value = false
    }
  }

  onMounted(() => {
    loadProjects()
  })
</script>

<template>
  <div class="min-h-screen flex flex-col">
    <Header />

    <main class="flex-grow">
      <!-- Hero Section -->
      <section class="py-16 px-4 bg-gradient-to-b from-ocean-50 to-white dark:from-deep-800 dark:to-deep-900">
        <div class="container mx-auto text-center">
          <h1 class="text-4xl md:text-5xl font-bold mb-4">
            <span class="text-gradient">Side Projects</span>
          </h1>
          <p class="text-xl text-deep-600 dark:text-deep-300 max-w-2xl mx-auto">
            探索我們的開源專案與實驗性作品
          </p>
        </div>
      </section>

      <!-- Projects Grid -->
      <section class="py-16 px-4">
        <div class="container mx-auto">
          <!-- Loading State -->
          <div v-if="loading" class="text-center py-12">
            <div class="inline-block animate-spin rounded-full h-12 w-12 border-4 border-ocean-500 border-t-transparent"></div>
            <p class="mt-4 text-deep-600 dark:text-deep-400">載入中...</p>
          </div>

          <!-- Error State -->
          <div v-else-if="error" class="text-center py-12">
            <p class="text-red-600 dark:text-red-400 mb-4">{{ error }}</p>
            <button @click="loadProjects" class="btn-primary">
              重新載入
            </button>
          </div>

          <!-- Projects Grid -->
          <div v-else-if="projects.length > 0" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            <ProjectCard
              v-for="project in projects"
              :key="project.name"
              :project="project"
            />
          </div>

          <!-- Empty State -->
          <div v-else class="text-center py-12">
            <p class="text-deep-600 dark:text-deep-400">目前沒有專案資料</p>
          </div>
        </div>
      </section>

      <!-- CTA Section -->
      <section class="py-16 px-4 bg-deep-50 dark:bg-deep-800">
        <div class="container mx-auto text-center">
          <h2 class="text-3xl font-bold mb-4 text-deep-900 dark:text-deep-50">
            開源貢獻
          </h2>
          <p class="text-lg text-deep-600 dark:text-deep-300 mb-8">
            我們相信開源的力量，持續為社群貢獻
          </p>
          <div class="flex flex-col sm:flex-row justify-center gap-4">
            <a
              href="https://github.com"
              target="_blank"
              rel="noopener noreferrer"
              class="btn-primary inline-flex items-center justify-center"
            >
              <svg class="w-5 h-5 mr-2" fill="currentColor" viewBox="0 0 24 24">
                <path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z" />
              </svg>
              GitHub
            </a>
            <RouterLink to="/contact" class="btn-secondary">
              聯絡我們
            </RouterLink>
          </div>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>
