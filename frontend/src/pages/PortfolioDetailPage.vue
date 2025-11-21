<script setup lang="ts">
  import { ref, onMounted } from 'vue'
  import { useRoute } from 'vue-router'
  import { getPortfolioById } from '@/services/api'
  import type { Portfolio } from '@/types'
  import Header from '@/components/layout/Header.vue'
  import Footer from '@/components/layout/Footer.vue'
  import PortfolioDetail from '@/components/sections/PortfolioDetail.vue'

  const route = useRoute()
  const portfolio = ref<Portfolio | null>(null)
  const loading = ref(true)
  const error = ref<string | null>(null)

  const loadPortfolio = async () => {
    try {
      loading.value = true
      error.value = null
      const portfolioId = route.params.id as string
      const response = await getPortfolioById(portfolioId)
      if (response.success && response.data) {
        portfolio.value = response.data
      } else {
        error.value = response.error || '無法載入作品集詳情'
      }
    } catch (err) {
      error.value = '載入作品集詳情時發生錯誤'
      console.error('Error loading portfolio detail:', err)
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
      <!-- Loading State -->
      <section v-if="loading" class="py-20 px-4">
        <div class="container mx-auto text-center">
          <div class="inline-block animate-spin rounded-full h-12 w-12 border-4 border-ocean-500 border-t-transparent"></div>
          <p class="mt-4 text-deep-600 dark:text-deep-400">載入中...</p>
        </div>
      </section>

      <!-- Error State -->
      <section v-else-if="error" class="py-20 px-4">
        <div class="container mx-auto text-center">
          <p class="text-red-600 dark:text-red-400 mb-4">{{ error }}</p>
          <div class="flex flex-col sm:flex-row justify-center gap-4">
            <button @click="loadPortfolio" class="btn-primary">
              重新載入
            </button>
            <RouterLink to="/portfolio" class="btn-secondary">
              返回作品集列表
            </RouterLink>
          </div>
        </div>
      </section>

      <!-- Portfolio Detail -->
      <section v-else-if="portfolio" class="py-16 px-4">
        <div class="container mx-auto">
          <PortfolioDetail :portfolio="portfolio" />
        </div>
      </section>

      <!-- Not Found -->
      <section v-else class="py-20 px-4">
        <div class="container mx-auto text-center">
          <h1 class="text-4xl font-bold text-deep-900 dark:text-deep-50 mb-4">
            找不到作品
          </h1>
          <p class="text-lg text-deep-600 dark:text-deep-300 mb-8">
            抱歉，無法找到您要查看的作品。
          </p>
          <RouterLink to="/portfolio" class="btn-primary">
            返回作品集列表
          </RouterLink>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>
