<script setup lang="ts">
  import { ref, onMounted, computed } from 'vue'
  import { useRoute } from 'vue-router'
  import { getBlogPostById } from '@/services/api'
  import type { BlogPost } from '@/types'
  import Header from '@/components/layout/Header.vue'
  import Footer from '@/components/layout/Footer.vue'

  const route = useRoute()
  const post = ref<BlogPost | null>(null)
  const loading = ref(true)
  const error = ref<string | null>(null)
  const showBackToTop = ref(false)

  const formattedContent = computed(() => {
    if (!post.value) return ''
    // Simple markdown-to-HTML conversion (basic implementation)
    // In production, you'd use a library like marked.js or markdown-it
    return post.value.content
      .replace(/^### (.*$)/gim, '<h3>$1</h3>')
      .replace(/^## (.*$)/gim, '<h2>$1</h2>')
      .replace(/^# (.*$)/gim, '<h1>$1</h1>')
      .replace(/\*\*(.*)\*\*/gim, '<strong>$1</strong>')
      .replace(/\*(.*)\*/gim, '<em>$1</em>')
      .replace(/```(\w+)?\n([\s\S]*?)```/gim, '<pre><code>$2</code></pre>')
      .replace(/`([^`]+)`/gim, '<code>$1</code>')
      .replace(/\n\n/g, '</p><p>')
      .replace(/\n/g, '<br>')
  })

  const loadPost = async () => {
    try {
      loading.value = true
      error.value = null
      const postId = route.params.id as string
      const response = await getBlogPostById(postId)
      if (response.success && response.data) {
        post.value = response.data
      } else {
        error.value = response.error || '無法載入文章'
      }
    } catch (err) {
      error.value = '載入文章時發生錯誤'
      console.error('Error loading post:', err)
    } finally {
      loading.value = false
    }
  }

  const handleScroll = () => {
    showBackToTop.value = window.scrollY > 300
  }

  const scrollToTop = () => {
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }

  onMounted(() => {
    loadPost()
    window.addEventListener('scroll', handleScroll)
  })
</script>

<template>
  <div class="min-h-screen flex flex-col">
    <Header />

    <main class="flex-grow">
      <!-- Loading State -->
      <section v-if="loading" class="py-20 px-4">
        <div class="container mx-auto text-center">
          <div class="inline-block animate-spin rounded-full h-12 w-12 border-4 border-ocean-500 border-t-transparent"></div>
          <p class="mt-4 text-deep-600 dark:text-deep-400">載入中...</p>
        </div>
      </section>

      <!-- Error State -->
      <section v-else-if="error" class="py-20 px-4">
        <div class="container mx-auto text-center">
          <p class="text-red-600 dark:text-red-400 mb-4">{{ error }}</p>
          <div class="flex flex-col sm:flex-row justify-center gap-4">
            <button @click="loadPost" class="btn-primary">
              重新載入
            </button>
            <RouterLink to="/blog" class="btn-secondary">
              返回部落格
            </RouterLink>
          </div>
        </div>
      </section>

      <!-- Post Content -->
      <article v-else-if="post" class="py-16 px-4">
        <div class="container mx-auto max-w-4xl">
          <!-- Post Header -->
          <header class="mb-8">
            <div class="flex items-center gap-3 mb-4">
              <span class="px-3 py-1 bg-ocean-100 dark:bg-ocean-900 text-ocean-700 dark:text-ocean-300 rounded-full text-sm font-medium">
                {{ post.category }}
              </span>
              <span class="text-deep-500 dark:text-deep-400">
                {{ new Date(post.published_at).toLocaleDateString('zh-TW') }}
              </span>
              <span class="text-deep-500 dark:text-deep-400">
                {{ post.reading_time }} 分鐘閱讀
              </span>
            </div>

            <h1 class="text-4xl md:text-5xl font-bold text-deep-900 dark:text-deep-50 mb-4">
              {{ post.title }}
            </h1>

            <p class="text-xl text-deep-600 dark:text-deep-300 leading-relaxed">
              {{ post.excerpt }}
            </p>

            <div class="flex items-center gap-2 mt-6 text-deep-500 dark:text-deep-400">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
              </svg>
              <span>{{ post.author }}</span>
            </div>

            <!-- Tags -->
            <div class="flex flex-wrap gap-2 mt-6">
              <span
                v-for="tag in post.tags"
                :key="tag"
                class="px-3 py-1 text-sm bg-deep-100 dark:bg-deep-800 text-deep-600 dark:text-deep-400 rounded"
              >
                #{{ tag }}
              </span>
            </div>
          </header>

          <!-- Post Content -->
          <div class="prose prose-lg dark:prose-invert max-w-none mb-12">
            <div v-html="formattedContent" class="markdown-content"></div>
          </div>

          <!-- Back to Blog -->
          <div class="pt-8 border-t border-deep-200 dark:border-deep-700">
            <RouterLink to="/blog" class="btn-secondary inline-block">
              ← 返回部落格
            </RouterLink>
          </div>
        </div>
      </article>

      <!-- Back to Top Button -->
      <button
        v-if="showBackToTop"
        @click="scrollToTop"
        class="fixed bottom-8 right-8 w-12 h-12 bg-ocean-500 text-white rounded-full shadow-lg hover:bg-ocean-600 transition-all duration-300 flex items-center justify-center z-50"
        aria-label="回到頂部"
      >
        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 10l7-7m0 0l7 7m-7-7v18" />
        </svg>
      </button>
    </main>

    <Footer />
  </div>
</template>

<style scoped>
.markdown-content {
  @apply text-deep-700 dark:text-deep-300;
}

.markdown-content :deep(h1) {
  @apply text-3xl font-bold mt-8 mb-4 text-deep-900 dark:text-deep-50;
}

.markdown-content :deep(h2) {
  @apply text-2xl font-bold mt-6 mb-3 text-deep-900 dark:text-deep-50;
}

.markdown-content :deep(h3) {
  @apply text-xl font-bold mt-4 mb-2 text-deep-900 dark:text-deep-50;
}

.markdown-content :deep(p) {
  @apply mb-4 leading-relaxed;
}

.markdown-content :deep(code) {
  @apply px-2 py-1 bg-deep-100 dark:bg-deep-800 rounded text-sm font-mono;
}

.markdown-content :deep(pre) {
  @apply bg-deep-900 text-deep-50 p-4 rounded-lg overflow-x-auto my-6;
}

.markdown-content :deep(pre code) {
  @apply bg-transparent p-0;
}

.markdown-content :deep(strong) {
  @apply font-bold text-deep-900 dark:text-deep-50;
}

.markdown-content :deep(em) {
  @apply italic;
}
</style>
