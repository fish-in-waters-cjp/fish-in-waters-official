<script setup lang="ts">
  defineProps<{
    videoId: string
    title: string
  }>()
</script>

<template>
  <div class="relative w-full h-full">
    <iframe
      :src="`https://www.youtube.com/embed/${videoId}?autoplay=1`"
      :title="title"
      frameborder="0"
      allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
      allowfullscreen
      class="absolute inset-0 w-full h-full"
    ></iframe>
  </div>
</template>
