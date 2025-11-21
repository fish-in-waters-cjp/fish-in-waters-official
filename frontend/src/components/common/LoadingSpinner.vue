<template>
  <div
    :class="[
      'flex items-center justify-center',
      containerClass,
    ]"
  >
    <!-- Spinner -->
    <div
      :class="[
        'animate-spin rounded-full border-solid',
        sizeClasses[size],
        colorClasses,
      ]"
      role="status"
      :aria-label="ariaLabel"
    >
      <span class="sr-only">{{ ariaLabel }}</span>
    </div>

    <!-- Loading text (optional) -->
    <span
      v-if="text"
      :class="[
        'ml-3 text-deep-600 dark:text-deep-300',
        textSizeClasses[size],
      ]"
    >
      {{ text }}
    </span>
  </div>
</template>

<script setup lang="ts">
  interface Props {
    size?: 'sm' | 'md' | 'lg' | 'xl'
    text?: string
    variant?: 'primary' | 'secondary' | 'white'
    containerClass?: string
    ariaLabel?: string
  }

  const props = withDefaults(defineProps<Props>(), {
    size: 'md',
    variant: 'primary',
    containerClass: '',
    ariaLabel: 'Loading',
  })

  const sizeClasses = {
    sm: 'h-4 w-4 border-2',
    md: 'h-8 w-8 border-3',
    lg: 'h-12 w-12 border-4',
    xl: 'h-16 w-16 border-4',
  }

  const textSizeClasses = {
    sm: 'text-sm',
    md: 'text-base',
    lg: 'text-lg',
    xl: 'text-xl',
  }

  const colorClasses =
    props.variant === 'primary'
      ? 'border-ocean-600 border-t-transparent dark:border-ocean-400 dark:border-t-transparent'
      : props.variant === 'secondary'
        ? 'border-deep-400 border-t-transparent dark:border-deep-500 dark:border-t-transparent'
        : 'border-white border-t-transparent'
</script>
