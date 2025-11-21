<script setup lang="ts">
  import type { ProcessStep as ProcessStepType } from '@/types'

  defineProps<{
    step: ProcessStepType
    isLast?: boolean
  }>()
</script>

<template>
  <div class="flex gap-6">
    <!-- Timeline Indicator -->
    <div class="flex flex-col items-center flex-shrink-0">
      <!-- Circle with Number -->
      <div class="w-12 h-12 rounded-full bg-ocean-500 text-white flex items-center justify-center font-bold text-lg">
        {{ step.order }}
      </div>
      <!-- Vertical Line -->
      <div
        v-if="!isLast"
        class="w-0.5 flex-grow bg-ocean-200 dark:bg-ocean-800 mt-4"
        style="min-height: 120px"
      ></div>
    </div>

    <!-- Content -->
    <div class="flex-grow pb-12">
      <div class="card p-6">
        <!-- Header -->
        <div class="flex items-start justify-between mb-4">
          <h3 class="text-2xl font-bold text-deep-900 dark:text-deep-50">
            {{ step.title }}
          </h3>
          <span class="px-3 py-1 bg-ocean-100 dark:bg-ocean-900 text-ocean-700 dark:text-ocean-300 rounded-full text-sm font-medium whitespace-nowrap ml-4">
            {{ step.duration }}
          </span>
        </div>

        <!-- Description -->
        <p class="text-deep-600 dark:text-deep-300 mb-4 leading-relaxed">
          {{ step.description }}
        </p>

        <!-- Details -->
        <div class="bg-deep-50 dark:bg-deep-800 rounded-lg p-4">
          <h4 class="text-sm font-semibold text-deep-700 dark:text-deep-300 mb-3">詳細內容：</h4>
          <ul class="space-y-2">
            <li
              v-for="detail in step.details"
              :key="detail"
              class="flex items-start text-sm text-deep-600 dark:text-deep-400"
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
                  d="M9 5l7 7-7 7"
                />
              </svg>
              {{ detail }}
            </li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</template>
