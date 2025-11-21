<script setup lang="ts">
  import { ref } from 'vue'
  import type { Video } from '@/types'
  import YouTubePlayer from './YouTubePlayer.vue'

  const { video } = defineProps<{
    video: Video
  }>()

  const showPlayer = ref(false)

  const handlePlayClick = () => {
    showPlayer.value = true
  }
</script>

<template>
  <div class="card overflow-hidden hover:shadow-xl transition-shadow duration-300">
    <!-- Thumbnail / Player -->
    <div class="relative aspect-video bg-deep-900">
      <!-- YouTube Player (lazy loaded) -->
      <YouTubePlayer
        v-if="showPlayer"
        :video-id="video.youtubeId"
        :title="video.title"
      />

      <!-- Thumbnail with Play Button -->
      <div v-else class="relative w-full h-full group cursor-pointer" @click="handlePlayClick">
        <img
          :src="video.thumbnail"
          :alt="video.title"
          class="w-full h-full object-cover"
          loading="lazy"
        />
        <!-- Overlay -->
        <div class="absolute inset-0 bg-black bg-opacity-30 group-hover:bg-opacity-40 transition-all duration-300 flex items-center justify-center">
          <!-- Play Button -->
          <div class="w-20 h-20 bg-ocean-500 rounded-full flex items-center justify-center group-hover:scale-110 transition-transform duration-300">
            <svg class="w-10 h-10 text-white ml-1" fill="currentColor" viewBox="0 0 24 24">
              <path d="M8 5v14l11-7z" />
            </svg>
          </div>
        </div>
        <!-- Duration Badge -->
        <div class="absolute bottom-4 right-4 bg-black bg-opacity-80 text-white px-2 py-1 rounded text-sm font-medium">
          {{ video.duration }}
        </div>
      </div>
    </div>

    <!-- Content -->
    <div class="p-6">
      <h3 class="text-xl font-bold text-deep-900 dark:text-deep-50 mb-2 line-clamp-2">
        {{ video.title }}
      </h3>

      <p class="text-deep-600 dark:text-deep-300 mb-4 leading-relaxed line-clamp-3">
        {{ video.description }}
      </p>

      <!-- Meta Info -->
      <div class="flex items-center justify-between text-sm text-deep-500 dark:text-deep-400">
        <span>{{ new Date(video.publishedAt).toLocaleDateString('zh-TW') }}</span>
        <div class="flex flex-wrap gap-2">
          <span
            v-for="tag in video.tags.slice(0, 2)"
            :key="tag"
            class="px-2 py-1 bg-ocean-100 dark:bg-ocean-900 text-ocean-700 dark:text-ocean-300 rounded text-xs font-medium"
          >
            {{ tag }}
          </span>
        </div>
      </div>
    </div>
  </div>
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
