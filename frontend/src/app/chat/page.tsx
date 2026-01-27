'use client';

import React, { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/lib/auth';
import ChatInterface from '@/components/ChatInterface';
import UserTaskDisplay from '@/components/UserTaskDisplay';

const ChatPage = () => {
  const { auth, isLoading: authLoading } = useAuth();
  const router = useRouter();
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    if (!auth?.user) {
      router.push('/login');
    } else {
      setIsLoading(false);
    }
  }, [auth, router]);

  if (isLoading) {
    return (
      <div className="flex justify-center items-center h-screen">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-gray-900"></div>
      </div>
    );
  }

  if (!auth?.user) {
    return null;
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-4xl mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-8">AI Task Assistant</h1>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          <div className="lg:col-span-1">
            <ChatInterface userId={auth.user.email} />
          </div>

          <div className="lg:col-span-1">
            <UserTaskDisplay userId={auth.user.email} />
          </div>
        </div>
      </div>
    </div>
  );
};

export default ChatPage;