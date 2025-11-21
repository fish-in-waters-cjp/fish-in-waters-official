<script setup lang="ts">
  import { ref, onMounted } from 'vue'
  import { getTeam } from '@/services/api'
  import type { TeamMember } from '@/types'
  import Header from '@/components/layout/Header.vue'
  import Footer from '@/components/layout/Footer.vue'
  import TeamMemberCard from '@/components/sections/TeamMemberCard.vue'

  const story = ref('')
  const members = ref<TeamMember[]>([])
  const loading = ref(true)
  const error = ref<string | null>(null)

  const loadTeam = async () => {
    try {
      loading.value = true
      error.value = null
      const response = await getTeam()
      if (response.success && response.data) {
        story.value = response.data.story || ''
        members.value = response.data.members || []
      } else {
        error.value = response.error || '無法載入團隊資料'
      }
    } catch (err) {
      error.value = '載入團隊時發生錯誤'
      console.error('Error loading team:', err)
    } finally {
      loading.value = false
    }
  }

  onMounted(() => {
    loadTeam()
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
            <span class="text-gradient">關於我們</span>
          </h1>
          <p class="text-xl text-deep-600 dark:text-deep-300 max-w-2xl mx-auto">
            認識混水摸魚團隊
          </p>
        </div>
      </section>

      <!-- Loading State -->
      <section v-if="loading" class="py-16 px-4">
        <div class="container mx-auto text-center">
          <div class="inline-block animate-spin rounded-full h-12 w-12 border-4 border-ocean-500 border-t-transparent"></div>
          <p class="mt-4 text-deep-600 dark:text-deep-400">載入中...</p>
        </div>
      </section>

      <!-- Error State -->
      <section v-else-if="error" class="py-16 px-4">
        <div class="container mx-auto text-center">
          <p class="text-red-600 dark:text-red-400 mb-4">{{ error }}</p>
          <button @click="loadTeam" class="btn-primary">
            重新載入
          </button>
        </div>
      </section>

      <!-- Team Content -->
      <template v-else>
        <!-- Brand Story -->
        <section class="py-16 px-4">
          <div class="container mx-auto max-w-4xl">
            <h2 class="text-3xl font-bold text-center mb-8 text-deep-900 dark:text-deep-50">
              品牌故事
            </h2>
            <div class="card p-8">
              <p class="text-lg text-deep-700 dark:text-deep-300 leading-relaxed">
                {{ story }}
              </p>
            </div>
          </div>
        </section>

        <!-- Team Members -->
        <section class="py-16 px-4 bg-deep-50 dark:bg-deep-800">
          <div class="container mx-auto">
            <h2 class="text-3xl font-bold text-center mb-12 text-deep-900 dark:text-deep-50">
              團隊成員
            </h2>

            <div v-if="members.length > 0" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
              <TeamMemberCard
                v-for="member in members"
                :key="member.name"
                :member="member"
              />
            </div>

            <div v-else class="text-center py-12">
              <p class="text-deep-600 dark:text-deep-400">目前沒有團隊成員資料</p>
            </div>
          </div>
        </section>

        <!-- CTA Section -->
        <section class="py-16 px-4">
          <div class="container mx-auto text-center">
            <h2 class="text-3xl font-bold mb-4 text-deep-900 dark:text-deep-50">
              想要與我們合作？
            </h2>
            <p class="text-lg text-deep-600 dark:text-deep-300 mb-8">
              歡迎與我們聯絡，討論您的專案需求
            </p>
            <div class="flex flex-col sm:flex-row justify-center gap-4">
              <RouterLink to="/contact" class="btn-primary">
                聯絡我們
              </RouterLink>
              <RouterLink to="/portfolio" class="btn-secondary">
                查看作品
              </RouterLink>
            </div>
          </div>
        </section>
      </template>
    </main>

    <Footer />
  </div>
</template>
