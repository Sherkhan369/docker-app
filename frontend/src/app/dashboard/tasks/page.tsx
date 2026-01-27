'use client';

import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { Task } from '@/types/task';
import { apiService } from '@/services/api';
import { useAuth } from '@/lib/auth';
import TaskList from '@/components/TaskList';
import AddTaskForm from '@/components/AddTaskForm';
import Link from 'next/link';

export default function TasksPage() {
  const { auth } = useAuth();
  const queryClient = useQueryClient();

  // Fetch tasks
  const tasksQuery = useQuery({
    queryKey: ['tasks'],
    queryFn: () => apiService.getTasks(),
    enabled: !!auth?.token,
  });

  // Delete task mutation
  const deleteMutation = useMutation({
    mutationFn: (taskId: string) => apiService.deleteTask(taskId),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['tasks'] });
    },
  });

  // Toggle completion mutation
  const toggleMutation = useMutation({
    mutationFn: (taskId: string) => apiService.toggleTaskCompletion(taskId),
    onSuccess: (updatedTask) => {
      queryClient.setQueryData(['tasks'], (oldTasks: Task[] = []) =>
        oldTasks.map(task =>
          task.id === updatedTask.id ? updatedTask : task
        )
      );
    },
  });

  if (tasksQuery.isLoading) {
    return (
      <div className="flex flex-col items-center justify-center py-16">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-primary mb-4"></div>
        <p className="text-muted-foreground">Loading your tasks...</p>
      </div>
    );
  }

  if (tasksQuery.isError) {
    return (
      <div className="bg-destructive/10 border border-destructive/20 text-destructive rounded-lg p-6 mb-8">
        <div className="flex items-start">
          <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 mr-2 mt-0.5 flex-shrink-0" viewBox="0 0 20 20" fill="currentColor">
            <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
          </svg>
          <span>Failed to load tasks. Please try again.</span>
        </div>
      </div>
    );
  }

  const tasks = tasksQuery.data || [];
  const completedTasks = tasks.filter(task => task.is_complete);
  const pendingTasks = tasks.filter(task => !task.is_complete);

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
      <div className="mb-8">
        <div className="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4">
          <div>
            <h1 className="text-3xl font-bold text-foreground">
              Your Tasks
            </h1>
            <p className="mt-2 text-muted-foreground">
              Manage your todo list and track your progress
            </p>
          </div>
          <Link
            href="/dashboard/tasks/new"
            className="inline-flex items-center justify-center px-6 py-3 bg-gradient-to-r from-primary to-accent text-white font-semibold rounded-lg shadow hover:shadow-lg transition-all duration-fast transform hover:-translate-y-0.5"
          >
            <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
            </svg>
            Add New Task
          </Link>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <div className="bg-card p-6 rounded-lg shadow border border-border">
          <div className="flex items-center">
            <div className="w-12 h-12 bg-primary/10 rounded-lg flex items-center justify-center mr-4">
              <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-primary" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
              </svg>
            </div>
            <div>
              <h3 className="text-sm font-medium text-muted-foreground">Total</h3>
              <p className="text-3xl font-bold text-foreground">{tasks.length}</p>
            </div>
          </div>
        </div>
        <div className="bg-card p-6 rounded-lg shadow border border-border">
          <div className="flex items-center">
            <div className="w-12 h-12 bg-emerald-500/10 rounded-lg flex items-center justify-center mr-4">
              <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-emerald-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <div>
              <h3 className="text-sm font-medium text-muted-foreground">Completed</h3>
              <p className="text-3xl font-bold text-emerald-500">{completedTasks.length}</p>
            </div>
          </div>
        </div>
        <div className="bg-card p-6 rounded-lg shadow border border-border">
          <div className="flex items-center">
            <div className="w-12 h-12 bg-accent/10 rounded-lg flex items-center justify-center mr-4">
              <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-accent" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <div>
              <h3 className="text-sm font-medium text-muted-foreground">Pending</h3>
              <p className="text-3xl font-bold text-accent">{pendingTasks.length}</p>
            </div>
          </div>
        </div>
      </div>

      <div className="mb-8">
        <AddTaskForm onSuccess={() => queryClient.invalidateQueries({ queryKey: ['tasks'] })} />
      </div>

      <div className="bg-card rounded-lg shadow border border-border p-6">
        <TaskList tasks={tasks} />
      </div>
    </div>
  );
}