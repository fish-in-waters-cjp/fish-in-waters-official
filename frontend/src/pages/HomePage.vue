<script setup lang="ts">
  import Header from '@/components/layout/Header.vue'
  import Footer from '@/components/layout/Footer.vue'
</script>

<template>
  <div class="min-h-screen flex flex-col">
    <Header />

    <main class="flex-grow">
      <!-- Hero Section -->
      <section class="py-20 px-4">
        <div class="container mx-auto text-center">
          <h1 class="text-4xl md:text-6xl font-bold mb-6">
            <span class="text-gradient">混水摸魚</span>
          </h1>
          <p class="text-xl md:text-2xl text-deep-600 dark:text-deep-300 mb-8 max-w-2xl mx-auto">
            三位工程師合力創建的技術服務品牌，提供網站製作、AI、自動化等服務
          </p>
          <div class="flex flex-col sm:flex-row justify-center gap-4">
            <RouterLink to="/services" class="btn-primary">
              探索服務
            </RouterLink>
            <RouterLink to="/contact" class="btn-secondary">
              聯絡我們
            </RouterLink>
          </div>
        </div>
      </section>

      <!-- Services Summary Section (placeholder) -->
      <section class="py-16 px-4 bg-deep-50 dark:bg-deep-800">
        <div class="container mx-auto">
          <h2 class="text-3xl font-bold text-center mb-12">我們的服務</h2>
          <p class="text-center text-deep-600 dark:text-deep-300">
            服務內容將在 Phase 3 完成後顯示
          </p>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>
