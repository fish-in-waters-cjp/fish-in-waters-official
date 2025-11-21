<script setup lang="ts">
  import { ref, onMounted } from 'vue'
  import { getPortfolioList } from '@/services/api'
  import type { Portfolio } from '@/types'
  import Header from '@/components/layout/Header.vue'
  import Footer from '@/components/layout/Footer.vue'
  import PortfolioCard from '@/components/sections/PortfolioCard.vue'

  const portfolios = ref<Portfolio[]>([])
  const loading = ref(true)
  const error = ref<string | null>(null)

  const loadPortfolio = async () => {
    try {
      loading.value = true
      error.value = null
      const response = await getPortfolioList()
      if (response.success && response.data) {
        portfolios.value = response.data
      } else {
        error.value = response.error || '無法載入作品集資料'
      }
    } catch (err) {
      error.value = '載入作品集時發生錯誤'
      console.error('Error loading portfolio:', err)
    } finally {
      loading.value = false
    }
  }

  onMounted(() => {
    loadPortfolio()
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
            <span class="text-gradient">作品集</span>
          </h1>
          <p class="text-xl text-deep-600 dark:text-deep-300 max-w-2xl mx-auto">
            探索我們為客戶打造的成功專案
          </p>
        </div>
      </section>

      <!-- Portfolio Grid -->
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
            <button @click="loadPortfolio" class="btn-primary">
              重新載入
            </button>
          </div>

          <!-- Portfolio Grid -->
          <div v-else-if="portfolios.length > 0" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            <PortfolioCard
              v-for="portfolio in portfolios"
              :key="portfolio.id"
              :portfolio="portfolio"
            />
          </div>

          <!-- Empty State -->
          <div v-else class="text-center py-12">
            <p class="text-deep-600 dark:text-deep-400">目前沒有作品資料</p>
          </div>
        </div>
      </section>

      <!-- CTA Section -->
      <section class="py-16 px-4 bg-ocean-50 dark:bg-deep-800">
        <div class="container mx-auto text-center">
          <h2 class="text-3xl font-bold mb-4 text-deep-900 dark:text-deep-50">
            想要打造您的專屬專案嗎？
          </h2>
          <p class="text-lg text-deep-600 dark:text-deep-300 mb-8">
            讓我們協助您實現技術願景
          </p>
          <div class="flex flex-col sm:flex-row justify-center gap-4">
            <RouterLink to="/contact" class="btn-primary">
              聯絡我們
            </RouterLink>
            <RouterLink to="/services" class="btn-secondary">
              查看服務
            </RouterLink>
          </div>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>
