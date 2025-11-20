<script setup lang="ts">
  import { ref, onMounted } from 'vue'
  import { getServices } from '@/services/api'
  import type { Service } from '@/types'
  import Header from '@/components/layout/Header.vue'
  import Footer from '@/components/layout/Footer.vue'
  import ServiceCard from '@/components/sections/ServiceCard.vue'

  const services = ref<Service[]>([])
  const loading = ref(true)
  const error = ref<string | null>(null)

  const loadServices = async () => {
    try {
      loading.value = true
      error.value = null
      const response = await getServices()
      if (response.success && response.data) {
        services.value = response.data
      } else {
        error.value = response.error || '無法載入服務資料'
      }
    } catch (err) {
      error.value = '載入服務時發生錯誤'
      console.error('Error loading services:', err)
    } finally {
      loading.value = false
    }
  }

  onMounted(() => {
    loadServices()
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
            <span class="text-gradient">我們的服務</span>
          </h1>
          <p class="text-xl text-deep-600 dark:text-deep-300 max-w-2xl mx-auto">
            提供網站製作、AI 解決方案與自動化流程，協助企業數位轉型
          </p>
        </div>
      </section>

      <!-- Services Grid -->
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
            <button @click="loadServices" class="btn-primary">
              重新載入
            </button>
          </div>

          <!-- Services Grid -->
          <div v-else-if="services.length > 0" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            <ServiceCard
              v-for="service in services"
              :key="service.id"
              :service="service"
            />
          </div>

          <!-- Empty State -->
          <div v-else class="text-center py-12">
            <p class="text-deep-600 dark:text-deep-400">目前沒有服務資料</p>
          </div>
        </div>
      </section>

      <!-- CTA Section -->
      <section class="py-16 px-4 bg-ocean-50 dark:bg-deep-800">
        <div class="container mx-auto text-center">
          <h2 class="text-3xl font-bold mb-4 text-deep-900 dark:text-deep-50">
            準備好開始您的專案了嗎？
          </h2>
          <p class="text-lg text-deep-600 dark:text-deep-300 mb-8">
            讓我們協助您實現技術願景
          </p>
          <div class="flex flex-col sm:flex-row justify-center gap-4">
            <RouterLink to="/contact" class="btn-primary">
              聯絡我們
            </RouterLink>
            <RouterLink to="/portfolio" class="btn-secondary">
              查看作品
            </RouterLink>
          </div>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>
