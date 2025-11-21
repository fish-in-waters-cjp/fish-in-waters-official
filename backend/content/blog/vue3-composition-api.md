---
id: vue3-composition-api
title: Vue 3 Composition API 深入解析
author: 混水摸魚團隊
published_at: 2024-01-15
category: frontend
tags:
  - Vue
  - JavaScript
  - Frontend
is_published: true
excerpt: 深入探討 Vue 3 Composition API 的設計理念與實踐技巧，幫助你更好地組織和重用程式碼。
reading_time: 10
---

# Vue 3 Composition API 深入解析

Vue 3 引入的 Composition API 為開發者提供了更靈活的程式碼組織方式。本文將深入探討 Composition API 的核心概念與最佳實踐。

## 為什麼需要 Composition API？

在大型專案中，Options API 可能會遇到以下問題：

1. **邏輯分散**：相關的程式碼被迫分散在不同的選項中
2. **程式碼重用困難**：Mixins 容易造成命名衝突
3. **TypeScript 支援不佳**：型別推導較為困難

## Composition API 的核心概念

### reactive 與 ref

```javascript
import { ref, reactive } from 'vue'

// ref：用於基本型別
const count = ref(0)

// reactive：用於物件
const state = reactive({
  name: 'Vue',
  version: 3
})
```

### computed 與 watch

```javascript
import { computed, watch } from 'vue'

const doubled = computed(() => count.value * 2)

watch(count, (newValue, oldValue) => {
  console.log(`Count changed from ${oldValue} to ${newValue}`)
})
```

## 實戰技巧

### 1. 使用 Composables 抽取邏輯

```javascript
// useCounter.js
export function useCounter() {
  const count = ref(0)
  const increment = () => count.value++
  const decrement = () => count.value--

  return { count, increment, decrement }
}
```

### 2. 結合 TypeScript

```typescript
interface User {
  name: string
  age: number
}

const user = ref<User>({
  name: 'Alice',
  age: 25
})
```

## 總結

Composition API 為 Vue 3 帶來了更強大的程式碼組織能力。透過合理使用 ref、reactive 和 composables，我們可以建立更易維護的應用程式。

## 延伸閱讀

- [Vue 3 官方文件](https://vuejs.org)
- [Composition API RFC](https://github.com/vuejs/rfcs)
