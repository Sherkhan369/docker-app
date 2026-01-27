'use client';

import { Moon, Sun } from 'lucide-react';
import { useTheme } from '@/contexts/ThemeContext';

export function ThemeToggle() {
  const { theme, toggleTheme, mounted } = useTheme();

  // Don't render until mounted to avoid hydration mismatches
  if (!mounted) {
    return (
      <div className="p-2 rounded-lg bg-muted animate-pulse">
        <div className="h-5 w-5 bg-muted-foreground/20 rounded-full" />
      </div>
    );
  }

  return (
    <button
      onClick={toggleTheme}
      aria-label="Toggle theme"
      className="p-2 rounded-lg hover:bg-accent/10 transition-colors duration-fast focus:outline-none focus:ring-2 focus:ring-ring border border-border bg-card shadow-sm"
    >
      {theme === 'dark' ? (
        <Sun className="h-5 w-5 text-primary" />
      ) : (
        <Moon className="h-5 w-5 text-secondary" />
      )}
    </button>
  );
}