<script setup lang="ts">
  import { ref } from 'vue'
  import { submitContact } from '@/services/api'
  import type { ContactSubmission } from '@/types'

  const form = ref<ContactSubmission>({
    name: '',
    email: '',
    company: '',
    message: '',
  })

  const errors = ref<Record<string, string>>({})
  const submitting = ref(false)
  const submitSuccess = ref(false)
  const submitError = ref<string | null>(null)

  const validateForm = (): boolean => {
    errors.value = {}

    // Name validation
    if (!form.value.name.trim()) {
      errors.value.name = '請輸入姓名'
    } else if (form.value.name.trim().length < 1 || form.value.name.length > 100) {
      errors.value.name = '姓名長度需在 1-100 字元之間'
    }

    // Email validation
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
    if (!form.value.email.trim()) {
      errors.value.email = '請輸入電子郵件'
    } else if (!emailRegex.test(form.value.email)) {
      errors.value.email = '請輸入有效的電子郵件地址'
    }

    // Company validation (optional)
    if (form.value.company && form.value.company.length > 100) {
      errors.value.company = '公司名稱不得超過 100 字元'
    }

    // Message validation
    if (!form.value.message.trim()) {
      errors.value.message = '請輸入訊息內容'
    } else if (form.value.message.trim().length < 10) {
      errors.value.message = '訊息內容至少需要 10 個字元'
    } else if (form.value.message.length > 5000) {
      errors.value.message = '訊息內容不得超過 5000 字元'
    }

    return Object.keys(errors.value).length === 0
  }

  const handleSubmit = async () => {
    // Reset states
    submitSuccess.value = false
    submitError.value = null

    // Validate form
    if (!validateForm()) {
      return
    }

    try {
      submitting.value = true
      const response = await submitContact(form.value)

      if (response.success) {
        submitSuccess.value = true
        // Reset form
        form.value = {
          name: '',
          email: '',
          company: '',
          message: '',
        }
      } else {
        submitError.value = response.message || '提交失敗，請稍後再試'
      }
    } catch (err) {
      console.error('Error submitting contact form:', err)
      submitError.value = '提交時發生錯誤，請稍後再試'
    } finally {
      submitting.value = false
    }
  }
</script>

<template>
  <div class="card p-8">
    <!-- Success Message -->
    <div
      v-if="submitSuccess"
      class="mb-6 p-4 bg-green-50 dark:bg-green-900/20 border border-green-200 dark:border-green-800 rounded-lg"
    >
      <div class="flex items-start">
        <svg
          class="w-6 h-6 text-green-600 dark:text-green-400 mr-3 flex-shrink-0 mt-0.5"
          fill="none"
          stroke="currentColor"
          viewBox="0 0 24 24"
        >
          <path
            stroke-linecap="round"
            stroke-linejoin="round"
            stroke-width="2"
            d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"
          />
        </svg>
        <div>
          <h3 class="font-semibold text-green-900 dark:text-green-100 mb-1">
            提交成功！
          </h3>
          <p class="text-green-700 dark:text-green-300">
            感謝您的聯絡！我們會盡快回覆您。
          </p>
        </div>
      </div>
    </div>

    <!-- Error Message -->
    <div
      v-if="submitError"
      class="mb-6 p-4 bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800 rounded-lg"
    >
      <div class="flex items-start">
        <svg
          class="w-6 h-6 text-red-600 dark:text-red-400 mr-3 flex-shrink-0 mt-0.5"
          fill="none"
          stroke="currentColor"
          viewBox="0 0 24 24"
        >
          <path
            stroke-linecap="round"
            stroke-linejoin="round"
            stroke-width="2"
            d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
          />
        </svg>
        <p class="text-red-700 dark:text-red-300">{{ submitError }}</p>
      </div>
    </div>

    <form @submit.prevent="handleSubmit" class="space-y-6">
      <!-- Name Field -->
      <div>
        <label for="name" class="block text-sm font-semibold text-deep-700 dark:text-deep-300 mb-2">
          姓名 <span class="text-red-500">*</span>
        </label>
        <input
          id="name"
          v-model="form.name"
          type="text"
          class="w-full px-4 py-3 rounded-lg border border-deep-300 dark:border-deep-600 bg-white dark:bg-deep-900 text-deep-900 dark:text-deep-50 focus:outline-none focus:ring-2 focus:ring-ocean-500"
          :class="{ 'border-red-500': errors.name }"
          placeholder="請輸入您的姓名"
          maxlength="100"
        />
        <p v-if="errors.name" class="mt-1 text-sm text-red-600 dark:text-red-400">
          {{ errors.name }}
        </p>
      </div>

      <!-- Email Field -->
      <div>
        <label for="email" class="block text-sm font-semibold text-deep-700 dark:text-deep-300 mb-2">
          電子郵件 <span class="text-red-500">*</span>
        </label>
        <input
          id="email"
          v-model="form.email"
          type="email"
          class="w-full px-4 py-3 rounded-lg border border-deep-300 dark:border-deep-600 bg-white dark:bg-deep-900 text-deep-900 dark:text-deep-50 focus:outline-none focus:ring-2 focus:ring-ocean-500"
          :class="{ 'border-red-500': errors.email }"
          placeholder="your.email@example.com"
        />
        <p v-if="errors.email" class="mt-1 text-sm text-red-600 dark:text-red-400">
          {{ errors.email }}
        </p>
      </div>

      <!-- Company Field -->
      <div>
        <label for="company" class="block text-sm font-semibold text-deep-700 dark:text-deep-300 mb-2">
          公司名稱（選填）
        </label>
        <input
          id="company"
          v-model="form.company"
          type="text"
          class="w-full px-4 py-3 rounded-lg border border-deep-300 dark:border-deep-600 bg-white dark:bg-deep-900 text-deep-900 dark:text-deep-50 focus:outline-none focus:ring-2 focus:ring-ocean-500"
          :class="{ 'border-red-500': errors.company }"
          placeholder="請輸入公司名稱"
          maxlength="100"
        />
        <p v-if="errors.company" class="mt-1 text-sm text-red-600 dark:text-red-400">
          {{ errors.company }}
        </p>
      </div>

      <!-- Message Field -->
      <div>
        <label for="message" class="block text-sm font-semibold text-deep-700 dark:text-deep-300 mb-2">
          訊息內容 <span class="text-red-500">*</span>
        </label>
        <textarea
          id="message"
          v-model="form.message"
          rows="6"
          class="w-full px-4 py-3 rounded-lg border border-deep-300 dark:border-deep-600 bg-white dark:bg-deep-900 text-deep-900 dark:text-deep-50 focus:outline-none focus:ring-2 focus:ring-ocean-500 resize-y"
          :class="{ 'border-red-500': errors.message }"
          placeholder="請描述您的需求或想詢問的問題..."
          maxlength="5000"
        ></textarea>
        <div class="flex justify-between items-center mt-1">
          <p v-if="errors.message" class="text-sm text-red-600 dark:text-red-400">
            {{ errors.message }}
          </p>
          <p class="text-sm text-deep-500 dark:text-deep-400 ml-auto">
            {{ form.message.length }} / 5000
          </p>
        </div>
      </div>

      <!-- Submit Button -->
      <div>
        <button
          type="submit"
          :disabled="submitting"
          class="w-full btn-primary disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center"
        >
          <svg
            v-if="submitting"
            class="animate-spin -ml-1 mr-3 h-5 w-5 text-white"
            xmlns="http://www.w3.org/2000/svg"
            fill="none"
            viewBox="0 0 24 24"
          >
            <circle
              class="opacity-25"
              cx="12"
              cy="12"
              r="10"
              stroke="currentColor"
              stroke-width="4"
            ></circle>
            <path
              class="opacity-75"
              fill="currentColor"
              d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
            ></path>
          </svg>
          {{ submitting ? '提交中...' : '送出訊息' }}
        </button>
      </div>
    </form>
  </div>
</template>
