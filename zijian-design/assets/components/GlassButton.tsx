import { cn } from "@/lib/utils";
import { forwardRef } from "react";
import type { ButtonHTMLAttributes } from "react";

type GlassButtonProps = ButtonHTMLAttributes<HTMLButtonElement> & {
  variant?: "glass" | "accent" | "ghost";
  size?: "sm" | "md" | "lg";
};

const sizeMap = {
  sm: "px-3 py-1.5 text-xs",
  md: "px-4 py-2 text-sm",
  lg: "px-6 py-3 text-base",
} as const;

export const GlassButton = forwardRef<HTMLButtonElement, GlassButtonProps>(
  function GlassButton(
    { variant = "glass", size = "md", className, children, ...props },
    ref,
  ) {
    const base =
      variant === "accent"
        ? "glass glass-glow text-neutral-900 dark:text-white"
        : variant === "ghost"
          ? "bg-transparent text-neutral-900 dark:text-neutral-100 hover:bg-white/10"
          : "glass text-neutral-900 dark:text-neutral-100";

    return (
      <button
        ref={ref}
        className={cn(
          base,
          sizeMap[size],
          "inline-flex items-center justify-center gap-2 rounded-full font-medium",
          "transition-all duration-200 active:scale-[0.98]",
          "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand-500 focus-visible:ring-offset-2 focus-visible:ring-offset-transparent",
          "disabled:opacity-50 disabled:pointer-events-none",
          className,
        )}
        {...props}
      >
        {children}
      </button>
    );
  },
);
