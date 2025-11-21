<script setup lang="ts">
  import { RouterView } from 'vue-router'
  import { useSEO } from '@/composables/useSEO'

  // Default SEO metadata for the site
  useSEO({
    title: '',
    description:
      '混水摸魚提供專業的網站製作、AI 解決方案與自動化服務。我們是一群熱愛技術的工程師，致力於為客戶打造高品質的數位產品。',
  })
</script>

<template>
  <div class="min-h-screen bg-white dark:bg-deep-900 transition-colors">
    <RouterView />
  </div>
</template>
