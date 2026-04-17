import { cn } from "@/lib/utils"; // adjust or inline: (...c: string[]) => c.filter(Boolean).join(" ")
import type { HTMLAttributes } from "react";

type GlassCardProps = HTMLAttributes<HTMLDivElement> & {
  variant?: "default" | "strong" | "soft";
};

export function GlassCard({
  variant = "default",
  className,
  children,
  ...props
}: GlassCardProps) {
  const surface =
    variant === "strong"
      ? "glass-strong"
      : variant === "soft"
        ? "glass-soft"
        : "glass";

  return (
    <div
      className={cn(
        surface,
        "p-6 text-neutral-900 dark:text-neutral-100",
        "transition-shadow duration-300",
        "focus-within:ring-2 focus-within:ring-brand-500 focus-within:ring-offset-2 focus-within:ring-offset-transparent",
        className,
      )}
      {...props}
    >
      {children}
    </div>
  );
}
