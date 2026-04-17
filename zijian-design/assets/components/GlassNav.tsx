import Link from "next/link";
import { cn } from "@/lib/utils";
import type { ReactNode } from "react";

type GlassNavProps = {
  brand?: ReactNode;
  links: { href: string; label: string }[];
  cta?: ReactNode;
  className?: string;
};

export function GlassNav({ brand, links, cta, className }: GlassNavProps) {
  return (
    <nav
      className={cn(
        "glass-strong",
        "sticky top-4 z-50 mx-auto flex max-w-5xl items-center justify-between",
        "px-5 py-3",
        className,
      )}
      aria-label="Primary"
    >
      <div className="flex items-center gap-3 text-neutral-900 dark:text-neutral-100">
        {brand ?? <span className="font-display text-lg font-semibold">Zijian</span>}
      </div>

      <ul className="hidden items-center gap-1 md:flex">
        {links.map((l) => (
          <li key={l.href}>
            <Link
              href={l.href}
              className={cn(
                "rounded-full px-4 py-2 text-sm font-medium",
                "text-neutral-700 hover:text-neutral-900 dark:text-neutral-300 dark:hover:text-neutral-100",
                "transition-colors",
                "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand-500 focus-visible:ring-offset-2 focus-visible:ring-offset-transparent",
              )}
            >
              {l.label}
            </Link>
          </li>
        ))}
      </ul>

      <div className="flex items-center gap-2">{cta}</div>
    </nav>
  );
}
