'use client';

import { useEffect, useState } from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { Menu, X, LayoutDashboard, ListTodo, PlusCircle, LogOut, Bot } from 'lucide-react';

import { cn } from '@/styles/responsive';
import { useAuth } from '@/lib/auth';
import { ThemeToggle } from '@/components/ThemeToggle';

// [Task]: T040
// [From]: specs/001-fullstack-todo-auth/spec.md FR-013 (responsive UI) + FR-014 (navigation)

export default function MobileNav() {
  const pathname = usePathname();
  const { auth, logout } = useAuth();

  const [open, setOpen] = useState(false);

  useEffect(() => {
    // Close the drawer when route changes
    setOpen(false);
  }, [pathname]);

  const navItems = [
    {
      href: '/dashboard',
      label: 'Dashboard',
      icon: LayoutDashboard,
    },
    {
      href: '/chat',
      label: 'AI Chatbot',
      icon: Bot,
    },
    {
      href: '/dashboard/tasks',
      label: 'Tasks',
      icon: ListTodo,
    },
    {
      href: '/dashboard/tasks/new',
      label: 'New Task',
      icon: PlusCircle,
    },
  ] as const;

  return (
    <header className="sticky top-0 z-50 border-b border-border bg-card shadow-sm">
      <div className="mx-auto flex h-16 max-w-7xl items-center justify-between px-4">
        <Link href="/" className="text-xl font-bold text-foreground flex items-center group">
          <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-primary to-accent flex items-center justify-center group-hover:scale-105 transition-transform duration-fast">
            <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
            </svg>
          </div>
          <span className="ml-2">Todo App</span>
        </Link>

        <div className="flex items-center space-x-3">
          <ThemeToggle />
          <button
            type="button"
            aria-label={open ? 'Close menu' : 'Open menu'}
            onClick={() => setOpen(v => !v)}
            className="inline-flex h-11 w-11 items-center justify-center rounded-lg bg-card text-foreground shadow border border-border transition-all duration-fast hover:shadow-md hover:bg-muted focus:outline-none focus:ring-2 focus:ring-ring"
          >
            {open ? <X className="h-6 w-6" /> : <Menu className="h-6 w-6" />}
          </button>
        </div>
      </div>

      {/* Drawer */}
      <div
        className={cn(
          'fixed inset-0 z-50 md:hidden',
          open ? 'pointer-events-auto' : 'pointer-events-none'
        )}
        aria-hidden={!open}
      >
        {/* Backdrop */}
        <div
          className={cn(
            'absolute inset-0 bg-black/50 transition-opacity',
            open ? 'opacity-100' : 'opacity-0'
          )}
          onClick={() => setOpen(false)}
        />

        {/* Panel */}
        <div
          className={cn(
            'absolute right-0 top-0 h-full w-80 max-w-[85vw] border-l border-border bg-card shadow-2xl transition-transform duration-slow',
            open ? 'translate-x-0' : 'translate-x-full'
          )}
          role="dialog"
          aria-modal="true"
        >
          <div className="flex h-16 items-center justify-between px-5 border-b border-border bg-card">
            <div className="min-w-0">
              <div className="text-lg font-semibold text-foreground">Menu</div>
              {auth?.user?.email ? (
                <div className="truncate text-sm text-muted-foreground flex items-center mt-1">
                  <div className="w-5 h-5 rounded-full bg-primary/10 flex items-center justify-center mr-2">
                    <svg xmlns="http://www.w3.org/2000/svg" className="h-3 w-3 text-primary" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                    </svg>
                  </div>
                  {auth.user.email.split('@')[0]}
                </div>
              ) : (
                <div className="text-sm text-muted-foreground">Not signed in</div>
              )}
            </div>
            <button
              type="button"
              aria-label="Close menu"
              onClick={() => setOpen(false)}
              className="inline-flex h-10 w-10 items-center justify-center rounded-lg bg-muted text-foreground shadow-sm transition-colors duration-fast hover:bg-muted/80 focus:outline-none focus:ring-2 focus:ring-ring"
            >
              <X className="h-5 w-5" />
            </button>
          </div>

          <nav className="px-4 py-5">
            <ul className="space-y-3">
              {navItems.map(item => {
                const Icon = item.icon;
                const active = pathname === item.href;

                return (
                  <li key={item.href}>
                    <Link
                      href={item.href}
                      className={cn(
                        'flex h-12 items-center gap-4 rounded-lg px-4 text-base font-medium transition-all duration-fast',
                        active
                          ? 'bg-primary/10 text-primary shadow-sm'
                          : 'text-foreground hover:bg-muted'
                      )}
                    >
                      <Icon className="h-5 w-5" />
                      <span>{item.label}</span>
                    </Link>
                  </li>
                );
              })}
            </ul>

            <div className="my-5 border-t border-border" />

            <button
              type="button"
              onClick={async () => {
                await logout();
                window.location.href = '/login';
              }}
              className="flex h-12 w-full items-center gap-4 rounded-lg px-4 text-base font-medium text-foreground transition-colors duration-fast hover:bg-destructive/10 hover:text-destructive"
            >
              <LogOut className="h-5 w-5" />
              <span>Sign out</span>
            </button>
          </nav>
        </div>
      </div>
    </header>
  );
}
