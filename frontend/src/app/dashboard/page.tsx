'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { apiService } from '@/services/api';
import FloatingChat from '@/components/FloatingChat';

export default function DashboardPage() {
  const [stats, setStats] = useState({
    total: 0,
    completed: 0,
    pending: 0
  });

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const tasks = await apiService.getTasks();

        const total = tasks.length;
        const completed = tasks.filter(task => task.is_complete).length;
        const pending = total - completed;

        setStats({
          total,
          completed,
          pending
        });
      } catch (error) {
        console.error('Error fetching task statistics:', error);
        // Set default values if there's an error
        setStats({
          total: 0,
          completed: 0,
          pending: 0
        });
      }
    };

    fetchStats();
  }, []);

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
      <div className="mb-10">
        <h1 className="text-3xl md:text-4xl font-bold text-foreground mb-2">
          Dashboard
        </h1>
        <p className="text-base md:text-lg text-muted-foreground">
          Manage your tasks and stay organized
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8 mb-10">
        <div className="lg:col-span-2">
          <div className="bg-card rounded-lg shadow p-8 border border-border">
            <h2 className="text-xl md:text-2xl font-bold text-foreground mb-6">
              Quick Actions
            </h2>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-5">
              <Link
                href="/dashboard/tasks"
                className="group flex flex-col items-center justify-center p-6 bg-primary/5 rounded-lg border border-primary/20 transition-all duration-fast transform group-hover:-translate-y-1 group-hover:shadow-md hover:scale-[1.02]"
              >
                <div className="w-14 h-14 bg-gradient-to-br from-primary to-accent rounded-lg flex items-center justify-center mb-4 group-hover:scale-110 transition-transform duration-fast shadow">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                  </svg>
                </div>
                <span className="text-lg font-semibold text-foreground mb-1">View Tasks</span>
                <span className="text-sm text-muted-foreground">Manage your tasks</span>
              </Link>

              <Link
                href="/dashboard/tasks/new"
                className="group flex flex-col items-center justify-center p-6 bg-accent/5 rounded-lg border border-accent/20 transition-all duration-fast transform group-hover:-translate-y-1 group-hover:shadow-md hover:scale-[1.02]"
              >
                <div className="w-14 h-14 bg-gradient-to-br from-accent to-primary rounded-lg flex items-center justify-center mb-4 group-hover:scale-110 transition-transform duration-fast shadow">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
                  </svg>
                </div>
                <span className="text-lg font-semibold text-foreground mb-1">Add New Task</span>
                <span className="text-sm text-muted-foreground">Create a new task</span>
              </Link>
            </div>
          </div>
        </div>

        <div className="bg-card rounded-lg shadow p-8 border border-border">
          <h2 className="text-xl md:text-2xl font-bold text-foreground mb-6">
            Statistics
          </h2>
          <div className="space-y-6">
            <div className="flex items-center justify-between pb-4 border-b border-border">
              <div className="flex items-center">
                <div className="w-12 h-12 bg-primary/10 rounded-lg flex items-center justify-center mr-4">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-primary" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                  </svg>
                </div>
                <div>
                  <span className="text-foreground font-medium block">Total Tasks</span>
                  <span className="text-sm text-muted-foreground">All your tasks</span>
                </div>
              </div>
              <span className="text-2xl font-bold text-foreground">{stats.total}</span>
            </div>

            <div className="flex items-center justify-between pb-4 border-b border-border">
              <div className="flex items-center">
                <div className="w-12 h-12 bg-emerald-500/10 rounded-lg flex items-center justify-center mr-4">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-emerald-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                </div>
                <div>
                  <span className="text-foreground font-medium block">Completed</span>
                  <span className="text-sm text-muted-foreground">Finished tasks</span>
                </div>
              </div>
              <span className="text-2xl font-bold text-emerald-500">{stats.completed}</span>
            </div>

            <div className="flex items-center justify-between">
              <div className="flex items-center">
                <div className="w-12 h-12 bg-accent/10 rounded-lg flex items-center justify-center mr-4">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-accent" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                </div>
                <div>
                  <span className="text-foreground font-medium block">Pending</span>
                  <span className="text-sm text-muted-foreground">To-do tasks</span>
                </div>
              </div>
              <span className="text-2xl font-bold text-accent">{stats.pending}</span>
            </div>
          </div>
        </div>
      </div>

      <div className="bg-card rounded-lg shadow p-8 border border-border">
        <div className="text-center">
          <div className="mx-auto w-28 h-28 bg-gradient-to-br from-primary/10 to-accent/10 rounded-lg flex items-center justify-center mb-6">
            <svg xmlns="http://www.w3.org/2000/svg" className="h-14 w-14 text-primary" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
            </svg>
          </div>
          <h3 className="text-2xl font-bold text-foreground mb-3">
            Ready to get started?
          </h3>
          <p className="text-muted-foreground mb-8 max-w-2xl mx-auto text-base">
            Begin organizing your tasks efficiently. Create your first task or browse existing ones to manage your productivity.
          </p>
          <Link
            href="/dashboard/tasks"
            className="inline-flex items-center px-7 py-4 bg-gradient-to-r from-primary to-accent text-white font-semibold rounded-lg shadow hover:shadow-lg transition-all duration-fast transform hover:-translate-y-0.5 active:scale-[0.98]"
          >
            View Your Tasks
            <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 ml-2" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M14 5l7 7m0 0l-7 7m7-7H3" />
            </svg>
          </Link>
        </div>
      </div>

      <FloatingChat />
    </div>
  );
}