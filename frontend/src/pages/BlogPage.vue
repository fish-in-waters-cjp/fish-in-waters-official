<script setup lang="ts">
  import { ref, onMounted, watch } from 'vue'
  import { getBlogPosts, getBlogCategories } from '@/services/api'
  import type { BlogPostSummary, BlogCategory, CategoryInfo } from '@/types'
  import Header from '@/components/layout/Header.vue'
  import Footer from '@/components/layout/Footer.vue'
  import BlogCard from '@/components/sections/BlogCard.vue'
  import CategoryFilter from '@/components/sections/CategoryFilter.vue'

  const posts = ref<BlogPostSummary[]>([])
  const categories = ref<CategoryInfo[]>([])
  const selectedCategory = ref<BlogCategory | null>(null)
  const loading = ref(true)
  const error = ref<string | null>(null)
  const currentPage = ref(1)
  const totalPages = ref(1)
  const pageSize = 9

  const loadCategories = async () => {
    try {
      const response = await getBlogCategories()
      if (response.success && response.data) {
        categories.value = response.data
      }
    } catch (err) {
      console.error('Error loading categories:', err)
    }
  }

  const loadPosts = async () => {
    try {
      loading.value = true
      error.value = null
      const response = await getBlogPosts(
        selectedCategory.value || undefined,
        undefined,
        currentPage.value,
        pageSize
      )
      if (response.success && response.data) {
        posts.value = response.data.items
        totalPages.value = response.data.total_pages
      } else {
        error.value = response.error || '無法載入文章資料'
      }
    } catch (err) {
      error.value = '載入文章時發生錯誤'
      console.error('Error loading posts:', err)
    } finally {
      loading.value = false
    }
  }

  const handleCategorySelect = (category: string | null) => {
    selectedCategory.value = category as BlogCategory | null
    currentPage.value = 1
  }

  const handlePageChange = (page: number) => {
    currentPage.value = page
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }

  watch([selectedCategory], () => {
    loadPosts()
  })

  onMounted(() => {
    loadCategories()
    loadPosts()
  })
</script>

<template>
  <div class="min-h-screen flex flex-col">
    <Header />

    <main class="flex-grow">
      <!-- Hero Section -->
      <section class="py-16 px-4 bg-gradient-to-b from-ocean-50 to-white dark:from-deep-800 dark:to-deep-900">
        <div class="container mx-auto text-center">
          <h1 class="text-4xl md:text-5xl font-bold mb-4">
            <span class="text-gradient">技術部落格</span>
          </h1>
          <p class="text-xl text-deep-600 dark:text-deep-300 max-w-2xl mx-auto">
            分享開發經驗與技術見解
          </p>
        </div>
      </section>

      <!-- Category Filter -->
      <section class="py-8 px-4 border-b border-deep-200 dark:border-deep-700">
        <div class="container mx-auto">
          <CategoryFilter
            :categories="categories"
            :selected-category="selectedCategory"
            @select="handleCategorySelect"
          />
        </div>
      </section>

      <!-- Blog Posts -->
      <section class="py-16 px-4">
        <div class="container mx-auto">
          <!-- Loading State -->
          <div v-if="loading" class="text-center py-12">
            <div class="inline-block animate-spin rounded-full h-12 w-12 border-4 border-ocean-500 border-t-transparent"></div>
            <p class="mt-4 text-deep-600 dark:text-deep-400">載入中...</p>
          </div>

          <!-- Error State -->
          <div v-else-if="error" class="text-center py-12">
            <p class="text-red-600 dark:text-red-400 mb-4">{{ error }}</p>
            <button @click="loadPosts" class="btn-primary">
              重新載入
            </button>
          </div>

          <!-- Posts Grid -->
          <div v-else-if="posts.length > 0">
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 mb-12">
              <BlogCard
                v-for="post in posts"
                :key="post.id"
                :post="post"
              />
            </div>

            <!-- Pagination -->
            <div v-if="totalPages > 1" class="flex justify-center items-center gap-2">
              <button
                @click="handlePageChange(currentPage - 1)"
                :disabled="currentPage === 1"
                class="px-4 py-2 rounded-lg border border-deep-300 dark:border-deep-600 disabled:opacity-50 disabled:cursor-not-allowed hover:bg-deep-100 dark:hover:bg-deep-800 transition-colors"
              >
                上一頁
              </button>

              <span class="px-4 py-2 text-deep-700 dark:text-deep-300">
                {{ currentPage }} / {{ totalPages }}
              </span>

              <button
                @click="handlePageChange(currentPage + 1)"
                :disabled="currentPage === totalPages"
                class="px-4 py-2 rounded-lg border border-deep-300 dark:border-deep-600 disabled:opacity-50 disabled:cursor-not-allowed hover:bg-deep-100 dark:hover:bg-deep-800 transition-colors"
              >
                下一頁
              </button>
            </div>
          </div>

          <!-- Empty State -->
          <div v-else class="text-center py-12">
            <p class="text-deep-600 dark:text-deep-400">目前沒有文章</p>
          </div>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>
