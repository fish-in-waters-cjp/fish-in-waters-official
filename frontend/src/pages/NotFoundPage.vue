<script setup lang="ts">
  import Header from '@/components/layout/Header.vue'
  import Footer from '@/components/layout/Footer.vue'
</script>

<template>
  <div class="min-h-screen flex flex-col">
    <Header />

    <main class="flex-grow flex items-center justify-center px-4">
      <div class="text-center">
        <h1 class="text-6xl font-bold text-ocean-500 mb-4">404</h1>
        <h2 class="text-2xl font-semibold text-deep-800 dark:text-deep-200 mb-4">
          頁面不存在
        </h2>
        <p class="text-deep-600 dark:text-deep-400 mb-8">
          抱歉，您要找的頁面似乎已經游走了...
        </p>
        <RouterLink to="/" class="btn-primary">
          返回首頁
        </RouterLink>
      </div>
    </main>

    <Footer />
  </div>
</template>
