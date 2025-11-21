<script setup lang="ts">
  import type { Portfolio } from '@/types'

  defineProps<{
    portfolio: Portfolio
  }>()
</script>

<template>
  <div class="max-w-4xl mx-auto">
    <!-- Hero Image -->
    <div class="mb-8 rounded-lg overflow-hidden">
      <img
        :src="portfolio.images[0]"
        :alt="portfolio.title"
        class="w-full aspect-video object-cover"
      />
    </div>

    <!-- Header -->
    <div class="mb-8">
      <div class="flex items-center gap-3 mb-4">
        <span class="px-3 py-1 bg-ocean-100 dark:bg-ocean-900 text-ocean-700 dark:text-ocean-300 rounded-full text-sm font-medium">
          {{ portfolio.category }}
        </span>
        <span class="text-deep-500 dark:text-deep-400">{{ portfolio.year }}</span>
      </div>
      <h1 class="text-4xl font-bold text-deep-900 dark:text-deep-50 mb-4">
        {{ portfolio.title }}
      </h1>
      <p class="text-xl text-deep-600 dark:text-deep-300 leading-relaxed">
        {{ portfolio.description }}
      </p>
    </div>

    <!-- Client Info -->
    <div class="mb-8 p-6 bg-deep-50 dark:bg-deep-800 rounded-lg">
      <h2 class="text-sm font-semibold text-deep-500 dark:text-deep-400 mb-2">客戶</h2>
      <p class="text-lg text-deep-900 dark:text-deep-50">{{ portfolio.client }}</p>
    </div>

    <!-- Technologies -->
    <div class="mb-8">
      <h2 class="text-2xl font-bold text-deep-900 dark:text-deep-50 mb-4">使用技術</h2>
      <div class="flex flex-wrap gap-3">
        <span
          v-for="tech in portfolio.technologies"
          :key="tech"
          class="px-4 py-2 bg-ocean-100 dark:bg-ocean-900 text-ocean-700 dark:text-ocean-300 rounded-lg font-medium"
        >
          {{ tech }}
        </span>
      </div>
    </div>

    <!-- Highlights -->
    <div class="mb-8">
      <h2 class="text-2xl font-bold text-deep-900 dark:text-deep-50 mb-4">專案亮點</h2>
      <ul class="space-y-3">
        <li
          v-for="highlight in portfolio.highlights"
          :key="highlight"
          class="flex items-start"
        >
          <svg
            class="w-6 h-6 text-ocean-500 dark:text-ocean-400 mr-3 mt-0.5 flex-shrink-0"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"
            />
          </svg>
          <span class="text-deep-700 dark:text-deep-300 leading-relaxed">{{ highlight }}</span>
        </li>
      </ul>
    </div>

    <!-- Challenge & Solution -->
    <div class="mb-8 grid md:grid-cols-2 gap-6">
      <div class="p-6 bg-red-50 dark:bg-red-900/20 rounded-lg">
        <h2 class="text-xl font-bold text-deep-900 dark:text-deep-50 mb-3">挑戰</h2>
        <p class="text-deep-700 dark:text-deep-300 leading-relaxed">
          {{ portfolio.challenges }}
        </p>
      </div>
      <div class="p-6 bg-green-50 dark:bg-green-900/20 rounded-lg">
        <h2 class="text-xl font-bold text-deep-900 dark:text-deep-50 mb-3">解決方案</h2>
        <p class="text-deep-700 dark:text-deep-300 leading-relaxed">
          {{ portfolio.solutions }}
        </p>
      </div>
    </div>

    <!-- Results -->
    <div class="mb-8 p-6 bg-ocean-50 dark:bg-ocean-900/20 rounded-lg">
      <h2 class="text-2xl font-bold text-deep-900 dark:text-deep-50 mb-4">成果</h2>
      <p class="text-lg text-deep-700 dark:text-deep-300 leading-relaxed">
        {{ portfolio.results }}
      </p>
    </div>

    <!-- Screenshots -->
    <div v-if="portfolio.images.length > 1" class="mb-8">
      <h2 class="text-2xl font-bold text-deep-900 dark:text-deep-50 mb-4">專案截圖</h2>
      <div class="grid md:grid-cols-2 gap-6">
        <div
          v-for="(image, index) in portfolio.images.slice(1)"
          :key="index"
          class="rounded-lg overflow-hidden"
        >
          <img
            :src="image"
            :alt="`${portfolio.title} - Screenshot ${index + 1}`"
            class="w-full aspect-video object-cover"
            loading="lazy"
          />
        </div>
      </div>
    </div>

    <!-- Testimonial -->
    <div v-if="portfolio.testimonial" class="mb-8 p-8 bg-deep-50 dark:bg-deep-800 rounded-lg">
      <svg
        class="w-10 h-10 text-ocean-500 dark:text-ocean-400 mb-4"
        fill="currentColor"
        viewBox="0 0 24 24"
      >
        <path d="M14.017 21v-7.391c0-5.704 3.731-9.57 8.983-10.609l.995 2.151c-2.432.917-3.995 3.638-3.995 5.849h4v10h-9.983zm-14.017 0v-7.391c0-5.704 3.748-9.57 9-10.609l.996 2.151c-2.433.917-3.996 3.638-3.996 5.849h3.983v10h-9.983z" />
      </svg>
      <blockquote class="text-lg text-deep-700 dark:text-deep-300 italic mb-4 leading-relaxed">
        "{{ portfolio.testimonial.quote }}"
      </blockquote>
      <div class="flex items-center">
        <div>
          <div class="font-semibold text-deep-900 dark:text-deep-50">
            {{ portfolio.testimonial.author }}
          </div>
          <div class="text-sm text-deep-500 dark:text-deep-400">
            {{ portfolio.testimonial.position }}
          </div>
        </div>
      </div>
    </div>

    <!-- Back Button -->
    <div class="text-center">
      <RouterLink to="/portfolio" class="btn-secondary inline-block">
        返回作品集列表
      </RouterLink>
    </div>
  </div>
</template>
