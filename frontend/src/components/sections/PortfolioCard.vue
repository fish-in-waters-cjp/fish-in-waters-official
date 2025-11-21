<script setup lang="ts">
  import type { Portfolio } from '@/types'

  defineProps<{
    portfolio: Portfolio
  }>()
</script>

<template>
  <RouterLink
    :to="`/portfolio/${portfolio.id}`"
    class="card overflow-hidden hover:shadow-xl transition-shadow duration-300 group"
  >
    <!-- Thumbnail -->
    <div class="relative aspect-video bg-deep-100 dark:bg-deep-700 overflow-hidden">
      <img
        :src="portfolio.thumbnail"
        :alt="portfolio.title"
        class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
        loading="lazy"
      />
      <!-- Featured Badge -->
      <div
        v-if="portfolio.featured"
        class="absolute top-4 right-4 bg-ocean-500 text-white px-3 py-1 rounded-full text-sm font-medium"
      >
        精選
      </div>
      <!-- Category Badge -->
      <div
        class="absolute bottom-4 left-4 bg-white dark:bg-deep-800 px-3 py-1 rounded-full text-sm font-medium text-deep-900 dark:text-deep-50"
      >
        {{ portfolio.category }}
      </div>
    </div>

    <!-- Content -->
    <div class="p-6">
      <div class="flex items-center justify-between mb-3">
        <h3 class="text-2xl font-bold text-deep-900 dark:text-deep-50">
          {{ portfolio.title }}
        </h3>
        <span class="text-sm text-deep-500 dark:text-deep-400">{{ portfolio.year }}</span>
      </div>

      <p class="text-deep-600 dark:text-deep-300 mb-4 leading-relaxed line-clamp-2">
        {{ portfolio.description }}
      </p>

      <!-- Technologies -->
      <div class="flex flex-wrap gap-2 mb-4">
        <span
          v-for="tech in portfolio.technologies.slice(0, 4)"
          :key="tech"
          class="px-2 py-1 text-xs font-medium bg-ocean-100 dark:bg-ocean-900 text-ocean-700 dark:text-ocean-300 rounded"
        >
          {{ tech }}
        </span>
        <span
          v-if="portfolio.technologies.length > 4"
          class="px-2 py-1 text-xs font-medium text-deep-500 dark:text-deep-400"
        >
          +{{ portfolio.technologies.length - 4 }}
        </span>
      </div>

      <!-- CTA -->
      <div class="flex items-center text-ocean-500 dark:text-ocean-400 font-medium">
        <span>查看詳情</span>
        <svg class="w-5 h-5 ml-1 group-hover:translate-x-1 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
        </svg>
      </div>
    </div>
  </RouterLink>
</template>

<style scoped>
.line-clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
