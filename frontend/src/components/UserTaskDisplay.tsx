'use client';

import React, { useState, useEffect } from 'react';
import { useAuth } from '@/lib/auth';
import TaskDisplay from '@/components/TaskDisplay';

interface Task {
  id: string;
  title: string;
  description?: string;
  isComplete: boolean;
  createdAt: Date;
  updatedAt: Date;
  dueDate?: Date;
  priority?: 'low' | 'medium' | 'high';
}

interface UserTaskDisplayProps {
  userId: string;
}

export default function UserTaskDisplay({ userId }: UserTaskDisplayProps) {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const { auth } = useAuth();

  useEffect(() => {
    if (!userId || !auth?.token) {
      setLoading(false);
      return;
    }

    const fetchUserTasks = async () => {
      try {
        setLoading(true);

        const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}/api/v1/users/${userId}/tasks`, {
          method: 'GET',
          headers: {
            'Authorization': `Bearer ${auth.token}`,
            'Content-Type': 'application/json',
          },
        });

        if (!response.ok) {
          throw new Error(`Failed to fetch tasks: ${response.status}`);
        }

        const data = await response.json();

        // Transform the API response to match our Task interface
        const transformedTasks: Task[] = data.map((task: any) => ({
          id: task.id,
          title: task.title,
          description: task.description,
          isComplete: task.is_complete || task.completed || false,
          createdAt: new Date(task.created_at || task.createdAt),
          updatedAt: new Date(task.updated_at || task.updatedAt),
          dueDate: task.due_date ? new Date(task.due_date) : undefined,
          priority: task.priority || 'medium',
        }));

        setTasks(transformedTasks);
      } catch (err) {
        console.error('Error fetching tasks:', err);
        setError(err instanceof Error ? err.message : 'Failed to fetch tasks');
      } finally {
        setLoading(false);
      }
    };

    fetchUserTasks();
  }, [userId, auth]);

  const handleToggleComplete = async (taskId: string, completed: boolean) => {
    if (!auth?.token) return;

    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}/api/v1/tasks/${taskId}`, {
        method: 'PUT',
        headers: {
          'Authorization': `Bearer ${auth.token}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          is_complete: completed,
        }),
      });

      if (response.ok) {
        setTasks(tasks.map(task =>
          task.id === taskId ? { ...task, isComplete: completed } : task
        ));
      }
    } catch (err) {
      console.error('Error updating task:', err);
    }
  };

  const handleDelete = async (taskId: string) => {
    if (!auth?.token) return;

    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}/api/v1/tasks/${taskId}`, {
        method: 'DELETE',
        headers: {
          'Authorization': `Bearer ${auth.token}`,
          'Content-Type': 'application/json',
        },
      });

      if (response.ok) {
        setTasks(tasks.filter(task => task.id !== taskId));
      }
    } catch (err) {
      console.error('Error deleting task:', err);
    }
  };

  const handleEdit = (taskId: string) => {
    // For now, just a placeholder - would normally open an edit modal/form
    console.log('Edit task:', taskId);
  };

  if (loading) {
    return (
      <div className="p-6 bg-white rounded-lg shadow">
        <h2 className="text-xl font-bold mb-4">Your Tasks</h2>
        <div className="flex justify-center items-center h-32">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-500"></div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="p-6 bg-white rounded-lg shadow">
        <h2 className="text-xl font-bold mb-4">Your Tasks</h2>
        <div className="text-red-500">Error: {error}</div>
      </div>
    );
  }

  return (
    <div className="p-6 bg-white rounded-lg shadow">
      <h2 className="text-xl font-bold mb-4">Your Tasks</h2>

      {tasks.length === 0 ? (
        <div className="text-gray-500 italic">No tasks found. Start a conversation to add tasks!</div>
      ) : (
        <div className="space-y-4">
          {tasks.map(task => (
            <TaskDisplay
              key={task.id}
              task={task}
              onToggleComplete={handleToggleComplete}
              onDelete={handleDelete}
              onEdit={handleEdit}
              userId={userId}
            />
          ))}
        </div>
      )}
    </div>
  );
}