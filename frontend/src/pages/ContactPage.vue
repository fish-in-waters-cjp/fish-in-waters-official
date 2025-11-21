<script setup lang="ts">
  import Header from '@/components/layout/Header.vue'
  import Footer from '@/components/layout/Footer.vue'
  import ContactForm from '@/components/sections/ContactForm.vue'
</script>

<template>
  <div class="min-h-screen flex flex-col">
    <Header />

    <main class="flex-grow">
      <!-- Hero Section -->
      <section class="py-16 px-4 bg-gradient-to-b from-ocean-50 to-white dark:from-deep-800 dark:to-deep-900">
        <div class="container mx-auto text-center">
          <h1 class="text-4xl md:text-5xl font-bold mb-4">
            <span class="text-gradient">聯絡我們</span>
          </h1>
          <p class="text-xl text-deep-600 dark:text-deep-300 max-w-2xl mx-auto">
            有任何問題或合作需求嗎？歡迎與我們聯繫
          </p>
        </div>
      </section>

      <!-- Contact Form Section -->
      <section class="py-16 px-4">
        <div class="container mx-auto max-w-3xl">
          <div class="grid md:grid-cols-3 gap-8 mb-12">
            <!-- Email -->
            <div class="text-center p-6 bg-deep-50 dark:bg-deep-800 rounded-lg">
              <svg
                class="w-12 h-12 text-ocean-500 dark:text-ocean-400 mx-auto mb-4"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  stroke-width="2"
                  d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"
                />
              </svg>
              <h3 class="font-semibold text-deep-900 dark:text-deep-50 mb-2">電子郵件</h3>
              <a
                href="mailto:contact@example.com"
                class="text-ocean-600 dark:text-ocean-400 hover:underline"
              >
                contact@example.com
              </a>
            </div>

            <!-- GitHub -->
            <div class="text-center p-6 bg-deep-50 dark:bg-deep-800 rounded-lg">
              <svg
                class="w-12 h-12 text-ocean-500 dark:text-ocean-400 mx-auto mb-4"
                fill="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"
                />
              </svg>
              <h3 class="font-semibold text-deep-900 dark:text-deep-50 mb-2">GitHub</h3>
              <a
                href="https://github.com"
                target="_blank"
                rel="noopener noreferrer"
                class="text-ocean-600 dark:text-ocean-400 hover:underline"
              >
                github.com/fish-in-waters
              </a>
            </div>

            <!-- YouTube -->
            <div class="text-center p-6 bg-deep-50 dark:bg-deep-800 rounded-lg">
              <svg
                class="w-12 h-12 text-ocean-500 dark:text-ocean-400 mx-auto mb-4"
                fill="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"
                />
              </svg>
              <h3 class="font-semibold text-deep-900 dark:text-deep-50 mb-2">YouTube</h3>
              <a
                href="https://youtube.com"
                target="_blank"
                rel="noopener noreferrer"
                class="text-ocean-600 dark:text-ocean-400 hover:underline"
              >
                @fish-in-waters
              </a>
            </div>
          </div>

          <ContactForm />
        </div>
      </section>

      <!-- FAQ Section -->
      <section class="py-16 px-4 bg-deep-50 dark:bg-deep-800">
        <div class="container mx-auto max-w-3xl">
          <h2 class="text-3xl font-bold text-center mb-12 text-deep-900 dark:text-deep-50">
            常見問題
          </h2>

          <div class="space-y-6">
            <div class="card p-6">
              <h3 class="text-lg font-semibold text-deep-900 dark:text-deep-50 mb-2">
                通常多久會回覆？
              </h3>
              <p class="text-deep-600 dark:text-deep-300">
                我們會在 1-2 個工作天內回覆您的訊息。如果是緊急需求，請在訊息中註明，我們會優先處理。
              </p>
            </div>

            <div class="card p-6">
              <h3 class="text-lg font-semibold text-deep-900 dark:text-deep-50 mb-2">
                提案需要費用嗎？
              </h3>
              <p class="text-deep-600 dark:text-deep-300">
                初步諮詢與專案評估是免費的。我們會先了解您的需求，再提供詳細的規劃與報價。
              </p>
            </div>

            <div class="card p-6">
              <h3 class="text-lg font-semibold text-deep-900 dark:text-deep-50 mb-2">
                可以先討論需求再決定是否合作嗎？
              </h3>
              <p class="text-deep-600 dark:text-deep-300">
                當然可以！我們提供免費的需求討論，幫助您更清楚了解專案範疇與可行性。
              </p>
            </div>

            <div class="card p-6">
              <h3 class="text-lg font-semibold text-deep-900 dark:text-deep-50 mb-2">
                接受遠端合作嗎？
              </h3>
              <p class="text-deep-600 dark:text-deep-300">
                是的，我們習慣遠端協作，使用線上會議與專案管理工具保持溝通。當然如果需要實體會議也歡迎討論。
              </p>
            </div>
          </div>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>
