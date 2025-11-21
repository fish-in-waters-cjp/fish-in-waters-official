---
id: tailwind-tips
title: TailwindCSS 實用技巧集錦
author: 混水摸魚團隊
published_at: 2024-02-15
category: frontend
tags:
  - CSS
  - TailwindCSS
  - Design
is_published: true
excerpt: 分享 TailwindCSS 開發中的實用技巧，提升開發效率與程式碼品質。
reading_time: 8
---

# TailwindCSS 實用技巧集錦

TailwindCSS 是一個實用優先的 CSS 框架。本文整理了一些實用技巧，幫助你更有效地使用 Tailwind。

## 自訂主題配置

在 `tailwind.config.js` 中擴展預設主題：

```javascript
module.exports = {
  theme: {
    extend: {
      colors: {
        ocean: {
          50: '#f0f9ff',
          500: '#0ea5e9',
          900: '#0c4a6e',
        }
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      }
    }
  }
}
```

## 使用 @apply 指令

建立可重用的元件樣式：

```css
.btn-primary {
  @apply px-4 py-2 bg-ocean-500 text-white rounded-lg;
  @apply hover:bg-ocean-600 transition-colors duration-200;
}
```

## 響應式設計

善用 Tailwind 的斷點系統：

```html
<div class="
  grid
  grid-cols-1
  md:grid-cols-2
  lg:grid-cols-3
  gap-4
">
  <!-- 內容 -->
</div>
```

## 深色模式支援

啟用並使用深色模式：

```javascript
// tailwind.config.js
module.exports = {
  darkMode: 'class',
  // ...
}
```

```html
<div class="bg-white dark:bg-gray-900 text-gray-900 dark:text-white">
  內容
</div>
```

## 效能優化

### 1. 清除未使用的樣式

確保正確配置 content 路徑：

```javascript
module.exports = {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  // ...
}
```

### 2. 使用 JIT 模式

Just-In-Time 模式提供更快的建構速度：

```javascript
module.exports = {
  mode: 'jit',
  // ...
}
```

## 總結

TailwindCSS 提供了強大而靈活的工具集。透過這些技巧，你可以更有效地利用 Tailwind 來建立美觀的使用者介面。
