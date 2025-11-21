<script setup lang="ts">
  import type { PricingInfo } from '@/types'

  defineProps<{
    pricing: PricingInfo
  }>()
</script>

<template>
  <div class="card p-6 hover:shadow-xl transition-shadow duration-300 flex flex-col h-full">
    <!-- Header -->
    <div class="mb-6">
      <h3 class="text-2xl font-bold text-deep-900 dark:text-deep-50 mb-2">
        {{ pricing.name }}
      </h3>
      <p class="text-deep-600 dark:text-deep-300 leading-relaxed">
        {{ pricing.description }}
      </p>
    </div>

    <!-- Price -->
    <div class="mb-6">
      <div class="text-3xl font-bold text-ocean-600 dark:text-ocean-400 mb-2">
        {{ pricing.basePrice }}
      </div>
      <div class="text-sm text-deep-500 dark:text-deep-400">
        參考範圍：{{ pricing.priceRange }}
      </div>
    </div>

    <!-- Features -->
    <div class="flex-grow mb-6">
      <h4 class="text-sm font-semibold text-deep-700 dark:text-deep-300 mb-3">服務內容：</h4>
      <ul class="space-y-2">
        <li
          v-for="feature in pricing.features"
          :key="feature"
          class="flex items-start"
        >
          <svg
            class="w-5 h-5 text-ocean-500 dark:text-ocean-400 mr-2 mt-0.5 flex-shrink-0"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M5 13l4 4L19 7"
            />
          </svg>
          <span class="text-sm text-deep-700 dark:text-deep-300">{{ feature }}</span>
        </li>
      </ul>
    </div>

    <!-- CTA Button -->
    <div class="mt-auto">
      <RouterLink
        to="/contact"
        class="block w-full text-center btn-primary"
      >
        立即諮詢
      </RouterLink>
    </div>
  </div>
</template>
