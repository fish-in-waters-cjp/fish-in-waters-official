/**
 * WCAG 2.1 AA Color Contrast Checker
 * Verifies that color combinations meet WCAG 2.1 AA standards
 * Run with: pnpm tsx scripts/check-color-contrast.ts
 */

import { hex, score } from 'wcag-contrast'

interface ColorPair {
  name: string
  foreground: string
  background: string
  size: 'normal' | 'large'
}

// WCAG 2.1 AA Requirements:
// Normal text: 4.5:1
// Large text (18pt+/14pt+ bold): 3:1
const WCAG_AA_NORMAL = 4.5
const WCAG_AA_LARGE = 3.0

const colorPairs: ColorPair[] = [
  // Light mode combinations
  {
    name: 'Light mode - Primary text on white',
    foreground: '#0f172a', // deep-900
    background: '#ffffff',
    size: 'normal',
  },
  {
    name: 'Light mode - Primary button text (ocean-700 on white)',
    foreground: '#075985', // ocean-700 - for button borders/text
    background: '#ffffff',
    size: 'normal',
  },
  {
    name: 'Light mode - White text on primary button (ocean-600)',
    foreground: '#ffffff',
    background: '#0369a1', // ocean-600 - for filled buttons
    size: 'normal',
  },
  {
    name: 'Light mode - Secondary text on white',
    foreground: '#64748b', // deep-500
    background: '#ffffff',
    size: 'normal',
  },
  {
    name: 'Light mode - Link color (ocean-600)',
    foreground: '#0369a1', // ocean-600 (updated)
    background: '#ffffff',
    size: 'normal',
  },

  // Dark mode combinations
  {
    name: 'Dark mode - Primary text on deep-900',
    foreground: '#f1f5f9', // deep-100
    background: '#0f172a', // deep-900
    size: 'normal',
  },
  {
    name: 'Dark mode - Secondary text on deep-900',
    foreground: '#cbd5e1', // deep-300
    background: '#0f172a', // deep-900
    size: 'normal',
  },
  {
    name: 'Dark mode - Primary button (ocean-400)',
    foreground: '#38bdf8', // ocean-400
    background: '#0f172a', // deep-900
    size: 'normal',
  },
  {
    name: 'Dark mode - Dark text on ocean-400 button',
    foreground: '#0f172a', // deep-900
    background: '#38bdf8', // ocean-400
    size: 'normal',
  },
  {
    name: 'Dark mode - Link color (ocean-400)',
    foreground: '#38bdf8', // ocean-400
    background: '#0f172a', // deep-900
    size: 'normal',
  },

  // Card backgrounds
  {
    name: 'Light mode - Text on card (ocean-50)',
    foreground: '#0f172a', // deep-900
    background: '#f0f9ff', // ocean-50
    size: 'normal',
  },
  {
    name: 'Dark mode - Text on card (deep-800)',
    foreground: '#f1f5f9', // deep-100
    background: '#1e293b', // deep-800
    size: 'normal',
  },
]

function checkContrast(pair: ColorPair): {
  ratio: number
  passes: boolean
  score: 'AAA' | 'AA' | 'AA Large' | 'Fail'
} {
  const ratio = hex(pair.foreground, pair.background)
  const wcagScore = score(ratio)
  const required = pair.size === 'large' ? WCAG_AA_LARGE : WCAG_AA_NORMAL
  const passes = ratio >= required

  return {
    ratio,
    passes,
    score: wcagScore as 'AAA' | 'AA' | 'AA Large' | 'Fail',
  }
}

function main() {
  console.log('\n🎨 WCAG 2.1 AA Color Contrast Check\n')
  console.log('=' .repeat(80))
  console.log()

  let allPassed = true
  const failures: string[] = []

  for (const pair of colorPairs) {
    const result = checkContrast(pair)
    const status = result.passes ? '✅' : '❌'
    const emoji = result.passes ? '  ' : '⚠️ '

    console.log(`${status} ${emoji}${pair.name}`)
    console.log(
      `   Foreground: ${pair.foreground} | Background: ${pair.background}`
    )
    console.log(
      `   Contrast Ratio: ${result.ratio.toFixed(2)}:1 | Score: ${result.score} | Required: ${pair.size === 'large' ? WCAG_AA_LARGE : WCAG_AA_NORMAL}:1`
    )
    console.log()

    if (!result.passes) {
      allPassed = false
      failures.push(
        `${pair.name} - ${result.ratio.toFixed(2)}:1 (required: ${pair.size === 'large' ? WCAG_AA_LARGE : WCAG_AA_NORMAL}:1)`
      )
    }
  }

  console.log('=' .repeat(80))
  console.log()

  if (allPassed) {
    console.log('✅ All color combinations pass WCAG 2.1 AA standards!')
    console.log(`📊 Tested ${colorPairs.length} color pairs`)
    process.exit(0)
  } else {
    console.log('❌ Some color combinations fail WCAG 2.1 AA standards:')
    console.log()
    failures.forEach((failure, index) => {
      console.log(`${index + 1}. ${failure}`)
    })
    console.log()
    console.log(
      '💡 Recommendation: Adjust colors in tailwind.config.js to meet WCAG 2.1 AA requirements'
    )
    process.exit(1)
  }
}

main()
