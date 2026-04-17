import type { Config } from "tailwindcss";
import plugin from "tailwindcss/plugin";

const config: Config = {
  darkMode: "class",
  content: [
    "./app/**/*.{ts,tsx,mdx}",
    "./components/**/*.{ts,tsx}",
    "./src/**/*.{ts,tsx,mdx}",
  ],
  theme: {
    extend: {
      // Zijian_design tokens — merge tokens_to_tailwind.py output here.
      colors: {
        brand: {
          400: "var(--color-brand-400)",
          500: "var(--color-brand-500)",
          600: "var(--color-brand-600)",
        },
        surface: {
          base: "var(--color-surface-base)",
          glass: {
            soft: "var(--color-surface-glass-soft)",
            DEFAULT: "var(--color-surface-glass)",
            strong: "var(--color-surface-glass-strong)",
          },
        },
      },
      borderRadius: {
        lg: "var(--radius-lg)",
        xl: "var(--radius-xl)",
        "2xl": "var(--radius-2xl)",
      },
      boxShadow: {
        glass: "var(--shadow-glass)",
        "glass-strong": "var(--shadow-glass-strong)",
      },
      backdropBlur: {
        glass: "var(--blur-glass)",
        "glass-strong": "var(--blur-glass-strong)",
      },
      fontFamily: {
        display: ["var(--font-display)", "SF Pro Display", "Inter", "system-ui", "sans-serif"],
        sans: ["var(--font-sans)", "Inter", "system-ui", "sans-serif"],
      },
    },
  },
  plugins: [
    plugin(({ addUtilities, theme }) => {
      addUtilities({
        ".glass": {
          "background-color": theme("colors.surface.glass.DEFAULT"),
          "backdrop-filter": "blur(20px) saturate(1.5)",
          "-webkit-backdrop-filter": "blur(20px) saturate(1.5)",
          border: "1px solid rgb(255 255 255 / 0.18)",
          "box-shadow": theme("boxShadow.glass"),
          "border-radius": theme("borderRadius.xl"),
        },
        ".glass-strong": {
          "background-color": theme("colors.surface.glass.strong"),
          "backdrop-filter": "blur(32px) saturate(1.8)",
          "-webkit-backdrop-filter": "blur(32px) saturate(1.8)",
          border: "1px solid rgb(255 255 255 / 0.25)",
          "box-shadow": theme("boxShadow.glass-strong"),
          "border-radius": theme("borderRadius.xl"),
        },
        ".glass-soft": {
          "background-color": theme("colors.surface.glass.soft"),
          "backdrop-filter": "blur(12px) saturate(1.4)",
          "-webkit-backdrop-filter": "blur(12px) saturate(1.4)",
          border: "1px solid rgb(255 255 255 / 0.12)",
          "border-radius": theme("borderRadius.lg"),
        },
        ".glass-glow": {
          "box-shadow":
            "0 8px 32px rgb(0 0 0 / 0.12), inset 0 1px 0 rgb(255 255 255 / 0.35), 0 0 0 1px var(--color-brand-500) inset",
        },
        "@media (prefers-reduced-transparency: reduce)": {
          ".glass, .glass-strong, .glass-soft": {
            "backdrop-filter": "none",
            "-webkit-backdrop-filter": "none",
            "background-color": "var(--color-surface-base)",
          },
        },
      });
    }),
  ],
};

export default config;
