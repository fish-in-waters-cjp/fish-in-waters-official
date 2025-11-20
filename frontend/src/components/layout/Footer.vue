<script setup lang="ts">
  import { RouterLink } from 'vue-router'

  const currentYear = new Date().getFullYear()

  const footerLinks = [
    {
      title: '服務',
      links: [
        { name: '網站製作', path: '/services' },
        { name: 'AI 解決方案', path: '/services' },
        { name: '自動化流程', path: '/services' },
      ],
    },
    {
      title: '資源',
      links: [
        { name: '作品案例', path: '/portfolio' },
        { name: '部落格', path: '/blog' },
        { name: 'YouTube', path: '/videos' },
      ],
    },
    {
      title: '關於',
      links: [
        { name: '團隊介紹', path: '/about' },
        { name: '接案流程', path: '/process' },
        { name: 'Side Projects', path: '/projects' },
      ],
    },
  ]

  const socialLinks = [
    {
      name: 'GitHub',
      url: 'https://github.com/fish-in-waters',
      icon: 'github',
    },
    {
      name: 'YouTube',
      url: 'https://youtube.com/@fish-in-waters',
      icon: 'youtube',
    },
  ]
</script>

<template>
  <footer class="bg-deep-100 dark:bg-deep-800 border-t border-deep-200 dark:border-deep-700">
    <div class="container mx-auto px-4 py-12">
      <div class="grid grid-cols-1 md:grid-cols-4 gap-8">
        <!-- Brand -->
        <div class="col-span-1">
          <RouterLink to="/" class="inline-block">
            <span class="text-xl font-bold text-gradient">混水摸魚</span>
          </RouterLink>
          <p class="mt-4 text-sm text-deep-600 dark:text-deep-400">
            三位工程師合力創建的技術服務品牌，提供網站製作、AI、自動化等服務。
          </p>
          <!-- Social Links -->
          <div class="flex space-x-4 mt-4">
            <a
              v-for="social in socialLinks"
              :key="social.name"
              :href="social.url"
              target="_blank"
              rel="noopener noreferrer"
              class="text-deep-500 hover:text-ocean-500 dark:text-deep-400 dark:hover:text-ocean-400 transition-colors"
              :aria-label="social.name"
            >
              <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                <path
                  v-if="social.icon === 'github'"
                  d="M12 0C5.374 0 0 5.373 0 12c0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23A11.509 11.509 0 0112 5.803c1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576C20.566 21.797 24 17.3 24 12c0-6.627-5.373-12-12-12z"
                />
                <path
                  v-if="social.icon === 'youtube'"
                  d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"
                />
              </svg>
            </a>
          </div>
        </div>

        <!-- Links -->
        <div
          v-for="section in footerLinks"
          :key="section.title"
          class="col-span-1"
        >
          <h3 class="font-semibold text-deep-900 dark:text-deep-100 mb-4">
            {{ section.title }}
          </h3>
          <ul class="space-y-2">
            <li v-for="link in section.links" :key="link.name">
              <RouterLink
                :to="link.path"
                class="text-sm text-deep-600 dark:text-deep-400 hover:text-ocean-500 dark:hover:text-ocean-400 transition-colors"
              >
                {{ link.name }}
              </RouterLink>
            </li>
          </ul>
        </div>
      </div>

      <!-- Bottom -->
      <div class="mt-12 pt-8 border-t border-deep-200 dark:border-deep-700">
        <div class="flex flex-col md:flex-row justify-between items-center">
          <p class="text-sm text-deep-500 dark:text-deep-400">
            © {{ currentYear }} 混水摸魚. All rights reserved.
          </p>
          <div class="flex space-x-4 mt-4 md:mt-0">
            <RouterLink
              to="/contact"
              class="text-sm text-deep-500 dark:text-deep-400 hover:text-ocean-500 dark:hover:text-ocean-400 transition-colors"
            >
              聯絡我們
            </RouterLink>
          </div>
        </div>
      </div>
    </div>
  </footer>
</template>
