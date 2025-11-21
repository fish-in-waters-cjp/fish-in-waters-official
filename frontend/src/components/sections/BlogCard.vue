<script setup lang="ts">
  import type { BlogPostSummary } from '@/types'

  defineProps<{
    post: BlogPostSummary
  }>()
</script>

<template>
  <RouterLink
    :to="`/blog/${post.id}`"
    class="card p-6 hover:shadow-xl transition-shadow duration-300 flex flex-col h-full group"
  >
    <!-- Category Badge -->
    <div class="mb-4">
      <span class="px-3 py-1 bg-ocean-100 dark:bg-ocean-900 text-ocean-700 dark:text-ocean-300 rounded-full text-sm font-medium">
        {{ post.category }}
      </span>
    </div>

    <!-- Title -->
    <h3 class="text-2xl font-bold text-deep-900 dark:text-deep-50 mb-3 line-clamp-2 group-hover:text-ocean-600 dark:group-hover:text-ocean-400 transition-colors">
      {{ post.title }}
    </h3>

    <!-- Excerpt -->
    <p class="text-deep-600 dark:text-deep-300 mb-4 leading-relaxed line-clamp-3 flex-grow">
      {{ post.excerpt }}
    </p>

    <!-- Meta Info -->
    <div class="flex items-center justify-between text-sm text-deep-500 dark:text-deep-400 pt-4 border-t border-deep-200 dark:border-deep-700">
      <div class="flex items-center gap-4">
        <span>{{ new Date(post.published_at).toLocaleDateString('zh-TW') }}</span>
        <span>{{ post.reading_time }} 分鐘</span>
      </div>
      <svg class="w-5 h-5 text-ocean-500 group-hover:translate-x-1 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
      </svg>
    </div>

    <!-- Tags -->
    <div class="flex flex-wrap gap-2 mt-4">
      <span
        v-for="tag in post.tags.slice(0, 3)"
        :key="tag"
        class="px-2 py-1 text-xs bg-deep-100 dark:bg-deep-800 text-deep-600 dark:text-deep-400 rounded"
      >
        #{{ tag }}
      </span>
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

.line-clamp-3 {
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
