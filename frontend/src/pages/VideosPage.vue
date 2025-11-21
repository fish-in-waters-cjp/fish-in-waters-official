<script setup lang="ts">
  import { ref, onMounted } from 'vue'
  import { getVideos } from '@/services/api'
  import type { Video } from '@/types'
  import Header from '@/components/layout/Header.vue'
  import Footer from '@/components/layout/Footer.vue'
  import VideoCard from '@/components/sections/VideoCard.vue'

  const videos = ref<Video[]>([])
  const loading = ref(true)
  const error = ref<string | null>(null)

  const loadVideos = async () => {
    try {
      loading.value = true
      error.value = null
      const response = await getVideos()
      if (response.success && response.data) {
        videos.value = response.data
      } else {
        error.value = response.error || '無法載入影片資料'
      }
    } catch (err) {
      error.value = '載入影片時發生錯誤'
      console.error('Error loading videos:', err)
    } finally {
      loading.value = false
    }
  }

  onMounted(() => {
    loadVideos()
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
            <span class="text-gradient">教學影片</span>
          </h1>
          <p class="text-xl text-deep-600 dark:text-deep-300 max-w-2xl mx-auto">
            分享技術知識與實戰經驗
          </p>
        </div>
      </section>

      <!-- Videos Grid -->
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
            <button @click="loadVideos" class="btn-primary">
              重新載入
            </button>
          </div>

          <!-- Videos Grid -->
          <div v-else-if="videos.length > 0" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            <VideoCard
              v-for="video in videos"
              :key="video.id"
              :video="video"
            />
          </div>

          <!-- Empty State -->
          <div v-else class="text-center py-12">
            <p class="text-deep-600 dark:text-deep-400">目前沒有影片資料</p>
          </div>
        </div>
      </section>

      <!-- CTA Section -->
      <section class="py-16 px-4 bg-deep-50 dark:bg-deep-800">
        <div class="container mx-auto text-center">
          <h2 class="text-3xl font-bold mb-4 text-deep-900 dark:text-deep-50">
            訂閱我們的 YouTube 頻道
          </h2>
          <p class="text-lg text-deep-600 dark:text-deep-300 mb-8">
            定期更新技術教學與實戰經驗分享
          </p>
          <div class="flex flex-col sm:flex-row justify-center gap-4">
            <a
              href="https://youtube.com"
              target="_blank"
              rel="noopener noreferrer"
              class="btn-primary inline-flex items-center justify-center"
            >
              <svg class="w-6 h-6 mr-2" fill="currentColor" viewBox="0 0 24 24">
                <path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z" />
              </svg>
              訂閱頻道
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
