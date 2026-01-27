'use client';

import { useState, useEffect } from 'react';
import { Bot, X, MessageCircle } from 'lucide-react';
import ChatInterface from './ChatInterface';

interface FloatingChatProps {
  userId?: string;
}

export default function FloatingChat({ userId }: FloatingChatProps) {
  const [isOpen, setIsOpen] = useState(false);
  const [hasUnread, setHasUnread] = useState(false);

  // Simulate unread message indicator
  useEffect(() => {
    // In a real app, this would come from notifications or WebSocket events
    // For now, we'll just show it briefly when the component mounts
    const timer = setTimeout(() => {
      setHasUnread(false);
    }, 5000);

    return () => clearTimeout(timer);
  }, []);

  return (
    <>
      {/* Floating chat button */}
      {!isOpen && (
        <button
          onClick={() => setIsOpen(true)}
          className="fixed bottom-6 right-6 z-50 w-14 h-14 bg-gradient-to-r from-primary to-accent text-white rounded-lg shadow-lg hover:shadow-xl transition-all duration-fast flex items-center justify-center group ring-4 ring-primary/20 hover:ring-primary/40 active:scale-95"
          aria-label="Open AI Chatbot"
        >
          {hasUnread ? (
            <span className="relative">
              <MessageCircle className="w-6 h-6" />
              <span className="absolute -top-1 -right-1 w-5 h-5 bg-destructive rounded-full flex items-center justify-center text-xs text-white animate-pulse">!</span>
            </span>
          ) : (
            <MessageCircle className="w-6 h-6" />
          )}
          <span className="sr-only">Open AI Chatbot</span>
        </button>
      )}

      {/* Chat panel */}
      {isOpen && (
        <div className="fixed inset-y-0 right-5 top-5 z-50 w-full max-w-[50%] bg-card shadow-2xl border-2  border-border flex flex-col animate-slide-in-left">
          {/* Header */}
          <div className="flex items-center justify-between p-5 border-b border-border bg-card">
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 rounded-lg bg-gradient-to-r from-primary to-accent flex items-center justify-center shadow">
                <Bot className="w-5 h-5 text-white" />
              </div>
              <div>
                <h2 className="text-lg font-semibold text-foreground">AI Assistant</h2>
                <p className="text-xs text-muted-foreground">Always here to help</p>
              </div>
            </div>
            <button
              onClick={() => setIsOpen(false)}
              className="p-2 rounded-lg hover:bg-muted text-muted-foreground transition-colors duration-fast"
              aria-label="Close chat"
            >
              <X className="w-5 h-5" />
            </button>
          </div>

          {/* Chat content */}
          <div className="flex-1 overflow-hidden">
            <ChatInterface userId={userId} />
          </div>
        </div>
      )}

      {/* Overlay when chat is open */}
      {isOpen && (
        <div
          className="fixed inset-0 bg-black bg-opacity-30 z-40 transition-opacity duration-slow animate-fade-in"
          onClick={() => setIsOpen(false)}
          aria-hidden="true"
        ></div>
      )}
    </>
  );
}