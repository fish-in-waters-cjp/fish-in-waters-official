<script setup lang="ts">
  import type { SideProject } from '@/types'

  defineProps<{
    project: SideProject
  }>()
</script>

<template>
  <div class="card p-6 hover:shadow-xl transition-shadow duration-300 flex flex-col h-full">
    <!-- Header -->
    <div class="flex items-start justify-between mb-4">
      <h3 class="text-2xl font-bold text-deep-900 dark:text-deep-50 flex-grow">
        {{ project.name }}
      </h3>
      <span
        class="px-2 py-1 text-xs rounded-full flex-shrink-0 ml-2"
        :class="
          project.status === 'active'
            ? 'bg-green-100 dark:bg-green-900 text-green-700 dark:text-green-300'
            : 'bg-yellow-100 dark:bg-yellow-900 text-yellow-700 dark:text-yellow-300'
        "
      >
        {{ project.status === 'active' ? '活躍' : '維護中' }}
      </span>
    </div>

    <!-- Description -->
    <p class="text-deep-600 dark:text-deep-300 mb-6 leading-relaxed flex-grow">
      {{ project.description }}
    </p>

    <!-- Tech Stack -->
    <div class="mb-6">
      <h4 class="text-sm font-semibold text-deep-700 dark:text-deep-300 mb-2">技術棧：</h4>
      <div class="flex flex-wrap gap-2">
        <span
          v-for="tech in project.tech_stack"
          :key="tech"
          class="px-3 py-1 text-sm bg-ocean-100 dark:bg-ocean-900 text-ocean-700 dark:text-ocean-300 rounded"
        >
          {{ tech }}
        </span>
      </div>
    </div>

    <!-- Links -->
    <div class="flex gap-3 pt-4 border-t border-deep-200 dark:border-deep-700">
      <a
        v-if="project.github_url"
        :href="project.github_url"
        target="_blank"
        rel="noopener noreferrer"
        class="flex items-center gap-2 px-4 py-2 bg-deep-100 dark:bg-deep-800 hover:bg-deep-200 dark:hover:bg-deep-700 rounded-lg transition-colors text-deep-700 dark:text-deep-300"
      >
        <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
          <path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z" />
        </svg>
        GitHub
      </a>
      <a
        v-if="project.demo_url"
        :href="project.demo_url"
        target="_blank"
        rel="noopener noreferrer"
        class="flex items-center gap-2 px-4 py-2 bg-ocean-500 hover:bg-ocean-600 text-white rounded-lg transition-colors"
      >
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
        </svg>
        Demo
      </a>
    </div>
  </div>
</template>
