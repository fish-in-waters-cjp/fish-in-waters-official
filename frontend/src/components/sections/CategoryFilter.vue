<script setup lang="ts">
  import type { CategoryInfo } from '@/types'

  defineProps<{
    categories: CategoryInfo[]
    selectedCategory: string | null
  }>()

  const emit = defineEmits<{
    select: [category: string | null]
  }>()
</script>

<template>
  <div class="flex flex-wrap gap-3">
    <!-- All Categories -->
    <button
      @click="emit('select', null)"
      class="px-4 py-2 rounded-lg font-medium transition-all duration-200"
      :class="
        selectedCategory === null
          ? 'bg-ocean-500 text-white shadow-md'
          : 'bg-deep-100 dark:bg-deep-800 text-deep-700 dark:text-deep-300 hover:bg-deep-200 dark:hover:bg-deep-700'
      "
    >
      全部
    </button>

    <!-- Category Filters -->
    <button
      v-for="category in categories"
      :key="category.id"
      @click="emit('select', category.id)"
      class="px-4 py-2 rounded-lg font-medium transition-all duration-200 flex items-center gap-2"
      :class="
        selectedCategory === category.id
          ? 'bg-ocean-500 text-white shadow-md'
          : 'bg-deep-100 dark:bg-deep-800 text-deep-700 dark:text-deep-300 hover:bg-deep-200 dark:hover:bg-deep-700'
      "
    >
      <span>{{ category.name }}</span>
      <span class="text-sm opacity-75">({{ category.count }})</span>
    </button>
  </div>
</template>
