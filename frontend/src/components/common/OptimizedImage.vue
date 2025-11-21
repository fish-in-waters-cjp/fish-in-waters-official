<template>
  <picture v-if="webpSrc">
    <source :srcset="webpSrc" type="image/webp" />
    <source :srcset="src" :type="imageType" />
    <img
      :src="src"
      :alt="alt"
      :width="width"
      :height="height"
      :loading="loading"
      :class="className"
      @load="onLoad"
      @error="onError"
    />
  </picture>
  <img
    v-else
    :src="src"
    :alt="alt"
    :width="width"
    :height="height"
    :loading="loading"
    :class="className"
    @load="onLoad"
    @error="onError"
  />
</template>

<script setup lang="ts">
  import { computed } from 'vue'

  interface Props {
    src: string
    alt: string
    width?: number
    height?: number
    loading?: 'lazy' | 'eager'
    className?: string
  }

  const props = withDefaults(defineProps<Props>(), {
    loading: 'lazy',
    className: '',
  })

  const emit = defineEmits<{
    load: []
    error: []
  }>()

  // Automatically detect if we have a WebP version
  // Convention: if image is /path/to/image.jpg, WebP version is /path/to/image.webp
  const webpSrc = computed(() => {
    if (!props.src) return null

    const ext = props.src.split('.').pop()?.toLowerCase()
    if (ext === 'webp') return null // Already WebP

    if (['jpg', 'jpeg', 'png'].includes(ext || '')) {
      return props.src.replace(/\.(jpg|jpeg|png)$/i, '.webp')
    }

    return null
  })

  const imageType = computed(() => {
    const ext = props.src.split('.').pop()?.toLowerCase()
    if (ext === 'jpg' || ext === 'jpeg') return 'image/jpeg'
    if (ext === 'png') return 'image/png'
    if (ext === 'svg') return 'image/svg+xml'
    if (ext === 'gif') return 'image/gif'
    return 'image/jpeg'
  })

  function onLoad() {
    emit('load')
  }

  function onError() {
    emit('error')
  }
</script>
