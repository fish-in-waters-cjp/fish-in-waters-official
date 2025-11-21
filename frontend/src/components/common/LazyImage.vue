<template>
  <div ref="elementRef" :class="containerClass">
    <OptimizedImage
      v-if="hasBeenVisible || !lazy"
      :src="src"
      :alt="alt"
      :width="width"
      :height="height"
      :loading="lazy ? 'lazy' : 'eager'"
      :class-name="className"
      @load="emit('load')"
      @error="emit('error')"
    />
    <div
      v-else
      :class="[
        'animate-pulse bg-gray-200 dark:bg-gray-700',
        className,
      ]"
      :style="{
        width: width ? `${width}px` : '100%',
        height: height ? `${height}px` : '100%',
      }"
    />
  </div>
</template>

<script setup lang="ts">
  import { useLazyLoad } from '@/composables/useLazyLoad'
  import OptimizedImage from './OptimizedImage.vue'

  interface Props {
    src: string
    alt: string
    width?: number
    height?: number
    lazy?: boolean
    className?: string
    containerClass?: string
  }

  const { src, alt, width, height, lazy, className, containerClass } = withDefaults(
    defineProps<Props>(),
    {
      lazy: true,
      className: '',
      containerClass: '',
    }
  )

  const emit = defineEmits<{
    load: []
    error: []
  }>()

  const { elementRef, hasBeenVisible } = useLazyLoad({
    threshold: 0.1,
    rootMargin: '100px',
  })
</script>
