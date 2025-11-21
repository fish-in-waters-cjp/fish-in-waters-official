<script setup lang="ts">
  import { ref, onMounted } from 'vue'
  import { getProcess } from '@/services/api'
  import type { ProcessStep, PricingInfo } from '@/types'
  import Header from '@/components/layout/Header.vue'
  import Footer from '@/components/layout/Footer.vue'
  import ProcessStepComponent from '@/components/sections/ProcessStep.vue'
  import PricingCard from '@/components/sections/PricingCard.vue'

  const steps = ref<ProcessStep[]>([])
  const pricing = ref<PricingInfo[]>([])
  const loading = ref(true)
  const error = ref<string | null>(null)

  const loadProcess = async () => {
    try {
      loading.value = true
      error.value = null
      const response = await getProcess()
      if (response.success && response.data) {
        steps.value = response.data.steps || []
        pricing.value = response.data.pricing || []
      } else {
        error.value = response.error || '無法載入流程資料'
      }
    } catch (err) {
      error.value = '載入流程時發生錯誤'
      console.error('Error loading process:', err)
    } finally {
      loading.value = false
    }
  }

  onMounted(() => {
    loadProcess()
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
            <span class="text-gradient">接案流程與報價</span>
          </h1>
          <p class="text-xl text-deep-600 dark:text-deep-300 max-w-2xl mx-auto">
            透明的流程與合理的報價，讓合作更順利
          </p>
        </div>
      </section>

      <!-- Loading State -->
      <section v-if="loading" class="py-16 px-4">
        <div class="container mx-auto text-center">
          <div class="inline-block animate-spin rounded-full h-12 w-12 border-4 border-ocean-500 border-t-transparent"></div>
          <p class="mt-4 text-deep-600 dark:text-deep-400">載入中...</p>
        </div>
      </section>

      <!-- Error State -->
      <section v-else-if="error" class="py-16 px-4">
        <div class="container mx-auto text-center">
          <p class="text-red-600 dark:text-red-400 mb-4">{{ error }}</p>
          <button @click="loadProcess" class="btn-primary">
            重新載入
          </button>
        </div>
      </section>

      <!-- Content -->
      <template v-else>
        <!-- Process Steps -->
        <section class="py-16 px-4">
          <div class="container mx-auto max-w-4xl">
            <div class="text-center mb-12">
              <h2 class="text-3xl font-bold text-deep-900 dark:text-deep-50 mb-4">
                合作流程
              </h2>
              <p class="text-lg text-deep-600 dark:text-deep-300">
                從需求討論到上線部署，每個步驟都清楚明確
              </p>
            </div>

            <div v-if="steps.length > 0">
              <ProcessStepComponent
                v-for="(step, index) in steps"
                :key="step.order"
                :step="step"
                :is-last="index === steps.length - 1"
              />
            </div>
            <div v-else class="text-center py-8 text-deep-600 dark:text-deep-400">
              目前沒有流程資料
            </div>
          </div>
        </section>

        <!-- Pricing Section -->
        <section class="py-16 px-4 bg-deep-50 dark:bg-deep-800">
          <div class="container mx-auto">
            <div class="text-center mb-12">
              <h2 class="text-3xl font-bold text-deep-900 dark:text-deep-50 mb-4">
                服務報價
              </h2>
              <p class="text-lg text-deep-600 dark:text-deep-300">
                透明的價格資訊，依照專案需求提供客製化報價
              </p>
            </div>

            <div v-if="pricing.length > 0" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
              <PricingCard
                v-for="price in pricing"
                :key="price.name"
                :pricing="price"
              />
            </div>
            <div v-else class="text-center py-8 text-deep-600 dark:text-deep-400">
              目前沒有報價資料
            </div>
          </div>
        </section>

        <!-- CTA Section -->
        <section class="py-16 px-4">
          <div class="container mx-auto text-center">
            <h2 class="text-3xl font-bold mb-4 text-deep-900 dark:text-deep-50">
              準備好開始您的專案了嗎？
            </h2>
            <p class="text-lg text-deep-600 dark:text-deep-300 mb-8">
              歡迎與我們聯絡，討論您的需求與想法
            </p>
            <div class="flex flex-col sm:flex-row justify-center gap-4">
              <RouterLink to="/contact" class="btn-primary">
                立即聯絡
              </RouterLink>
              <RouterLink to="/portfolio" class="btn-secondary">
                查看作品集
              </RouterLink>
            </div>
          </div>
        </section>
      </template>
    </main>

    <Footer />
  </div>
</template>
