module.exports = {
  content: [
    "./index.html",
    "./admin.php",
    "./tqf3.html",
    "./privacy.html",
    "./lessons/**/*.html",
    "./simulations/**/*.{html,js}",
    "./data/worksheets/**/*.html",
    "./assets/js/**/*.js"
  ],
  safelist: [
    'dark',
    'w-7',
    'w-2',
    'bg-cyan-400',
    'bg-slate-600',
    'hover:bg-slate-400',
    'bg-cyan-500',
    'text-slate-950',
    'text-slate-400',
    'hover:text-white',
    'font-bold',
    'shadow-md',
    'border-brand-300/40',
    'dark:bg-brand-950',
    'hidden',
    'flex',
    'lg:flex',
    'lg:hidden'
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        brand: {
          50: '#f0f9ff',
          100: '#e0f2fe',
          200: '#bae6fd',
          500: '#0284c7',
          600: '#0369a1',
          700: '#075985',
          800: '#0c4a6e',
          900: '#082f49',
        },
        cyber: '#00f0ff',
        darkBg: '#090d16',
        darkCard: '#111827',
        darkSurface: '#1f2937'
      },
      fontFamily: {
        sans: ['Prompt', 'Sarabun', 'sans-serif'],
        heading: ['Kanit', 'sans-serif'],
        tech: ['Chakra Petch', 'sans-serif'],
        mono: ['JetBrains Mono', 'monospace'],
        brand: ['Outfit', 'sans-serif']
      },
      animation: {
        'float': 'floating 4s ease-in-out infinite',
        'pulse-glow': 'pulseGlow 2.5s infinite',
        'spin-slow': 'spin 12s linear infinite',
        'bounce-slow': 'bounceSlow 3s infinite ease-in-out',
      },
      keyframes: {
        floating: {
          '0%, 100%': { transform: 'translateY(0px)' },
          '50%': { transform: 'translateY(-12px)' },
        },
        pulseGlow: {
          '0%, 100%': { opacity: '0.4', transform: 'scale(1)' },
          '50%': { opacity: '0.8', transform: 'scale(1.05)' },
        },
        bounceSlow: {
          '0%, 100%': { transform: 'translateY(0)' },
          '50%': { transform: 'translateY(-8px)' }
        }
      }
    }
  },
  plugins: [],
}
