<template>
  <div
    :class="[
      'flex flex-col items-center justify-center',
      'p-8 text-center',
      containerClass,
    ]"
  >
    <!-- Icon -->
    <div
      v-if="icon"
      class="mb-4 text-6xl opacity-50"
      :class="iconClass"
    >
      {{ icon }}
    </div>

    <!-- Title -->
    <h3
      class="text-lg font-semibold text-deep-900 dark:text-deep-100 mb-2"
    >
      {{ title }}
    </h3>

    <!-- Description -->
    <p
      v-if="description"
      class="text-sm text-deep-500 dark:text-deep-400 max-w-md mb-6"
    >
      {{ description }}
    </p>

    <!-- Action Button (optional) -->
    <slot name="action">
      <button
        v-if="actionText"
        @click="emit('action')"
        class="px-6 py-2 bg-ocean-600 text-white rounded-lg hover:bg-ocean-700 transition-colors dark:bg-ocean-400 dark:text-deep-900"
      >
        {{ actionText }}
      </button>
    </slot>
  </div>
</template>

<script setup lang="ts">
  interface Props {
    icon?: string
    title: string
    description?: string
    actionText?: string
    containerClass?: string
    iconClass?: string
  }

  withDefaults(defineProps<Props>(), {
    containerClass: '',
    iconClass: '',
  })

  const emit = defineEmits<{
    action: []
  }>()
</script>
