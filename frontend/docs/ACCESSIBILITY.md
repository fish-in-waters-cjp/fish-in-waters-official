# Accessibility Guidelines

## WCAG 2.1 AA Compliance

This project follows WCAG 2.1 AA accessibility standards to ensure the website is usable by everyone, including people with disabilities.

## Color Contrast

All color combinations in the design system meet WCAG 2.1 AA contrast requirements:

### Light Mode

- **Primary Text**: `deep-900` (#0f172a) on white - 17.85:1 ✅ AAA
- **Secondary Text**: `deep-500` (#64748b) on white - 4.76:1 ✅ AA
- **Links**: `ocean-600` (#0369a1) on white - 5.93:1 ✅ AA
- **Buttons (Filled)**: White text on `ocean-600` (#0369a1) - 5.93:1 ✅ AA
- **Buttons (Outlined)**: `ocean-700` (#075985) on white - 7.56:1 ✅ AAA

### Dark Mode

- **Primary Text**: `deep-100` (#f1f5f9) on `deep-900` (#0f172a) - 16.30:1 ✅ AAA
- **Secondary Text**: `deep-300` (#cbd5e1) on `deep-900` (#0f172a) - 12.02:1 ✅ AAA
- **Links**: `ocean-400` (#38bdf8) on `deep-900` - 8.33:1 ✅ AAA
- **Buttons**: `ocean-400` (#38bdf8) - 8.33:1 ✅ AAA

## Button Color Usage

To ensure WCAG 2.1 AA compliance, use the following button styles:

### Light Mode
```vue
<!-- Filled primary button -->
<button class="bg-ocean-600 text-white hover:bg-ocean-700">
  Click me
</button>

<!-- Outlined primary button -->
<button class="border-2 border-ocean-700 text-ocean-700 hover:bg-ocean-50">
  Click me
</button>
```

### Dark Mode
```vue
<!-- Use ocean-400 for dark mode buttons -->
<button class="bg-ocean-400 text-deep-900 dark:bg-ocean-400 dark:text-deep-900">
  Click me
</button>
```

## Testing

Run the color contrast checker to verify compliance:

```bash
pnpm check:contrast
```

## Additional Accessibility Features

### Keyboard Navigation
- All interactive elements are keyboard accessible
- Focus indicators are clearly visible
- Skip links allow users to jump to main content

### ARIA Labels
- Appropriate ARIA labels on interactive elements
- ARIA live regions for dynamic content updates
- Proper heading hierarchy (h1-h6)

### Screen Reader Support
- Semantic HTML elements (header, nav, main, article, footer)
- Alt text for all images
- Form labels properly associated with inputs

### Theme Support
- Respects system color scheme preference
- Manual theme toggle with persistent preference
- No flash of unstyled content (FOUC) on theme switch

## Resources

- [WCAG 2.1 Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)
- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)
- [Color Contrast Analyzer](https://www.tpgi.com/color-contrast-checker/)
