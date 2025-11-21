<script setup lang="ts">
  import { ref } from 'vue'
  import { RouterLink } from 'vue-router'
  import ThemeToggle from '@/components/common/ThemeToggle.vue'

  const isMenuOpen = ref(false)

  const navLinks = [
    { name: '服務', path: '/services' },
    { name: '作品', path: '/portfolio' },
    { name: '流程', path: '/process' },
    { name: '影片', path: '/videos' },
    { name: '部落格', path: '/blog' },
    { name: '關於', path: '/about' },
    { name: '專案', path: '/projects' },
  ]

  const toggleMenu = () => {
    isMenuOpen.value = !isMenuOpen.value
  }

  const closeMenu = () => {
    isMenuOpen.value = false
  }
</script>

<template>
  <header class="sticky top-0 z-50 bg-white/80 dark:bg-deep-900/80 backdrop-blur-md border-b border-deep-200 dark:border-deep-700">
    <nav class="container mx-auto px-4 py-4">
      <div class="flex items-center justify-between">
        <!-- Logo -->
        <RouterLink to="/" class="flex items-center space-x-2" @click="closeMenu">
          <span class="text-xl font-bold text-gradient">混水摸魚</span>
        </RouterLink>

        <!-- Desktop Navigation -->
        <div class="hidden md:flex items-center space-x-6">
          <RouterLink
            v-for="link in navLinks"
            :key="link.path"
            :to="link.path"
            class="text-deep-600 dark:text-deep-300 hover:text-ocean-500 dark:hover:text-ocean-400 transition-colors"
          >
            {{ link.name }}
          </RouterLink>
          <RouterLink to="/contact" class="btn-primary text-sm">
            聯絡我們
          </RouterLink>
          <ThemeToggle />
        </div>

        <!-- Mobile Menu Button -->
        <button
          class="md:hidden p-2 text-deep-600 dark:text-deep-300"
          @click="toggleMenu"
          aria-label="Toggle menu"
        >
          <svg
            class="w-6 h-6"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              v-if="!isMenuOpen"
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M4 6h16M4 12h16M4 18h16"
            />
            <path
              v-else
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M6 18L18 6M6 6l12 12"
            />
          </svg>
        </button>
      </div>

      <!-- Mobile Navigation -->
      <div
        v-if="isMenuOpen"
        class="md:hidden mt-4 pb-4 border-t border-deep-200 dark:border-deep-700"
      >
        <div class="flex flex-col space-y-3 pt-4">
          <RouterLink
            v-for="link in navLinks"
            :key="link.path"
            :to="link.path"
            class="text-deep-600 dark:text-deep-300 hover:text-ocean-500 dark:hover:text-ocean-400 transition-colors py-2"
            @click="closeMenu"
          >
            {{ link.name }}
          </RouterLink>
          <RouterLink
            to="/contact"
            class="btn-primary text-sm text-center"
            @click="closeMenu"
          >
            聯絡我們
          </RouterLink>
        </div>
      </div>
    </nav>
  </header>
</template>
