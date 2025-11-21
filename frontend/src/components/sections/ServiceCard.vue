<script setup lang="ts">
  import type { Service } from '@/types'

  defineProps<{
    service: Service
  }>()
</script>

<template>
  <div class="card p-6 hover:shadow-xl transition-shadow duration-300">
    <!-- Icon -->
    <div class="flex items-center justify-center w-16 h-16 rounded-full bg-ocean-100 dark:bg-ocean-900 mb-4">
      <svg
        v-if="service.icon === 'globe'"
        class="w-8 h-8 text-ocean-500 dark:text-ocean-400"
        fill="none"
        stroke="currentColor"
        viewBox="0 0 24 24"
      >
        <path
          stroke-linecap="round"
          stroke-linejoin="round"
          stroke-width="2"
          d="M3.055 11H5a2 2 0 012 2v1a2 2 0 002 2 2 2 0 012 2v2.945M8 3.935V5.5A2.5 2.5 0 0010.5 8h.5a2 2 0 012 2 2 2 0 104 0 2 2 0 012-2h1.064M15 20.488V18a2 2 0 012-2h3.064M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
        />
      </svg>
      <svg
        v-else-if="service.icon === 'sparkles'"
        class="w-8 h-8 text-ocean-500 dark:text-ocean-400"
        fill="none"
        stroke="currentColor"
        viewBox="0 0 24 24"
      >
        <path
          stroke-linecap="round"
          stroke-linejoin="round"
          stroke-width="2"
          d="M5 3v4M3 5h4M6 17v4m-2-2h4m5-16l2.286 6.857L21 12l-5.714 2.143L13 21l-2.286-6.857L5 12l5.714-2.143L13 3z"
        />
      </svg>
      <svg
        v-else-if="service.icon === 'cog'"
        class="w-8 h-8 text-ocean-500 dark:text-ocean-400"
        fill="none"
        stroke="currentColor"
        viewBox="0 0 24 24"
      >
        <path
          stroke-linecap="round"
          stroke-linejoin="round"
          stroke-width="2"
          d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"
        />
        <path
          stroke-linecap="round"
          stroke-linejoin="round"
          stroke-width="2"
          d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"
        />
      </svg>
    </div>

    <!-- Content -->
    <h3 class="text-2xl font-bold mb-3 text-deep-900 dark:text-deep-50">
      {{ service.name }}
    </h3>
    <p class="text-deep-600 dark:text-deep-300 mb-4 leading-relaxed">
      {{ service.description }}
    </p>

    <!-- Use Cases -->
    <div class="mb-4">
      <h4 class="text-sm font-semibold text-deep-700 dark:text-deep-300 mb-2">適用情境：</h4>
      <ul class="space-y-1">
        <li
          v-for="useCase in service.use_cases"
          :key="useCase"
          class="text-sm text-deep-600 dark:text-deep-400 flex items-start"
        >
          <svg
            class="w-4 h-4 text-ocean-500 dark:text-ocean-400 mr-2 mt-0.5 flex-shrink-0"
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
          {{ useCase }}
        </li>
      </ul>
    </div>

    <!-- Value Proposition -->
    <div class="pt-4 border-t border-deep-200 dark:border-deep-700">
      <p class="text-sm text-ocean-600 dark:text-ocean-400 font-medium">
        {{ service.value_proposition }}
      </p>
    </div>
  </div>
</template>
