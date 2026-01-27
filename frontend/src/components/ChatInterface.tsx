'use client';

import { useState, useRef, useEffect } from 'react';
import { useAuth } from '@/lib/auth';
import { apiService as api } from '@/services/api';
import { Bot, Send, User } from 'lucide-react';

interface Message {
  id: string;
  role: 'user' | 'assistant' | 'system';
  content: string;
  timestamp: Date;
}

interface Conversation {
  id: string;
  title?: string;
  createdAt: Date;
  updatedAt: Date;
}

interface ChatInterfaceProps {
  userId?: string;
}

export default function ChatInterface({ userId }: ChatInterfaceProps) {
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [messages, setMessages] = useState<Message[]>([]);
  const [conversations, setConversations] = useState<Conversation[]>([]);
  const [selectedConversation, setSelectedConversation] = useState<string | null>(null);
  const { auth, isLoading: authLoading } = useAuth();
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  useEffect(() => {
    if (auth?.user?.id) {
      loadConversations();
    }
  }, [auth]);

  const loadConversations = async () => {
    try {
      if (!auth?.user?.id) return;

      const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}/api/v1/chat/users/${auth.user.id}/conversations`, {
        headers: {
          'Authorization': `Bearer ${auth.token}`,
          'Content-Type': 'application/json',
        },
      });
      const response_data = await response.json();
      setConversations(response_data.map((conv: any) => ({
        id: conv.id,
        title: conv.title || 'Untitled',
        createdAt: new Date(conv.created_at),
        updatedAt: new Date(conv.updated_at),
      })));
    } catch (error) {
      console.error('Failed to load conversations:', error);
    }
  };

  const loadConversation = async (conversationId: string) => {
    try {
      if (!auth?.user?.id) return;

      const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}/api/v1/chat/users/${auth.user.id}/conversations/${conversationId}`, {
        headers: {
          'Authorization': `Bearer ${auth.token}`,
          'Content-Type': 'application/json',
        },
      });
      const response_data = await response.json();
      const conversationData = response_data;

      setSelectedConversation(conversationId);
      setMessages(conversationData.messages.map((msg: any) => ({
        id: msg.id,
        role: msg.role,
        content: msg.content,
        timestamp: new Date(msg.timestamp),
      })));
    } catch (error) {
      console.error('Failed to load conversation:', error);
    }
  };

  const createNewConversation = () => {
    setSelectedConversation(null);
    setMessages([]);
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!input.trim()) {
      // Input is empty, show feedback
      const errorMessage: Message = {
        id: Date.now().toString(),
        role: 'system',
        content: 'Please enter a message to send.',
        timestamp: new Date(),
      };
      setMessages(prev => [...prev, errorMessage]);
      return;
    }

    if (isLoading) {
      // Already processing, show feedback
      return;
    }

    if (authLoading || !auth?.user?.id) {
      // User not authenticated or still loading, show feedback
      const errorMessage: Message = {
        id: Date.now().toString(),
        role: 'system',
        content: authLoading ? 'Please wait while authenticating...' : 'You must be logged in to send messages.',
        timestamp: new Date(),
      };
      setMessages(prev => [...prev, errorMessage]);
      return;
    }

    // Add user message to UI immediately
    const userMessage: Message = {
      id: Date.now().toString(),
      role: 'user',
      content: input,
      timestamp: new Date(),
    };

    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setIsLoading(true);

    try {
      // Send to backend API
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000'}/api/v1/chat/users/${auth.user.id}/chat`, {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${auth.token}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message: input,
          conversation_id: selectedConversation || undefined,
        }),
      });
      const response_data = await response.json();

      const { response: aiResponse, conversation_id } = response_data;

      // Add AI response to messages
      const aiMessage: Message = {
        id: Date.now().toString(),
        role: 'assistant',
        content: aiResponse,
        timestamp: new Date(),
      };

      setMessages(prev => [...prev, aiMessage]);
      setSelectedConversation(conversation_id);

      // Reload conversations list to include the new one if it was created
      loadConversations();
    } catch (error) {
      console.error('Failed to send message:', error);

      // Add error message to UI
      const errorMessage: Message = {
        id: Date.now().toString(),
        role: 'system',
        content: 'Sorry, I encountered an error processing your request. Please try again.',
        timestamp: new Date(),
      };

      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const formatTime = (date: Date) => {
    return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  return (
    <div className="flex h-full w-full">
      {/* Sidebar */}
      <div className="w-64 border-r border-border flex flex-col bg-muted/30">
        <div className="p-4 border-b border-border">
          <button
            onClick={createNewConversation}
            className="w-full px-4 py-3 bg-gradient-to-r from-primary to-accent text-white rounded-lg hover:shadow-md transition-all duration-fast shadow flex items-center justify-center active:scale-[0.98] font-medium"
          >
            <svg className="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
            </svg>
            New Chat
          </button>
        </div>
        <div className="flex-1 p-3 overflow-y-auto">
          <div className="space-y-1">
            {conversations.map((conversation) => (
              <button
                key={conversation.id}
                className={`w-full text-left px-3 py-3 rounded-lg truncate transition-all duration-fast ${
                  selectedConversation === conversation.id
                    ? 'bg-primary/10 text-primary shadow-sm'
                    : 'hover:bg-muted text-foreground'
                }`}
                onClick={() => loadConversation(conversation.id)}
              >
                <div className="flex items-center">
                  <svg className="w-4 h-4 mr-2 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
                  </svg>
                  <span className="truncate">{conversation.title || 'Untitled Conversation'}</span>
                </div>
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* Main Chat Area */}
      <div className="flex-1 flex flex-col">
        <div className="flex-1 overflow-hidden">
          <div className="h-full px-5 pb-5 overflow-y-auto">
            <div className="space-y-5 py-5">
              {messages.length === 0 ? (
                <div className="flex flex-col items-center justify-center h-full text-center text-muted-foreground">
                  <Bot className="h-16 w-16 mb-5 text-muted-foreground/50" />
                  <h3 className="text-xl font-semibold mb-2">Welcome to AI Chatbot</h3>
                  <p className="text-sm text-muted-foreground">Start a conversation to manage your tasks using natural language.</p>
                </div>
              ) : (
                messages.map((message) => (
                  <div
                    key={message.id}
                    className={`flex gap-4 ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
                  >
                    {message.role !== 'user' && (
                      <div className="w-10 h-10 rounded-lg bg-gradient-to-r from-primary to-accent flex items-center justify-center flex-shrink-0 shadow">
                        <Bot className="w-5 h-5 text-white" />
                      </div>
                    )}

                    <div className={`max-w-[85%] rounded-lg p-5 ${
                      message.role === 'user'
                        ? 'bg-gradient-to-r from-primary to-accent text-white rounded-br-none shadow'
                        : message.role === 'system'
                          ? 'bg-destructive/10 text-destructive rounded-bl-none shadow border border-destructive/20'
                          : 'bg-card rounded-bl-none shadow border border-border'
                    }`}>
                      <div className="whitespace-pre-wrap text-sm leading-relaxed">{message.content}</div>
                      <div className={`text-xs mt-2.5 ${
                        message.role === 'user'
                          ? 'text-white/70'
                          : 'text-muted-foreground'
                      }`}>
                        {formatTime(message.timestamp)}
                      </div>
                    </div>

                    {message.role === 'user' && (
                      <div className="w-10 h-10 rounded-lg bg-secondary flex items-center justify-center flex-shrink-0 shadow">
                        <User className="w-5 h-5 text-secondary-foreground" />
                      </div>
                    )}
                  </div>
                ))
              )}
              {isLoading && (
                <div className="flex gap-4 justify-start">
                  <div className="w-10 h-10 rounded-lg bg-gradient-to-r from-primary to-accent flex items-center justify-center flex-shrink-0 shadow">
                    <Bot className="w-5 h-5 text-white" />
                  </div>
                  <div className="bg-card rounded-lg rounded-bl-none p-5 shadow border border-border">
                    <div className="flex items-center space-x-1.5">
                      <div className="h-2 w-2 bg-muted-foreground rounded-full animate-bounce"></div>
                      <div className="h-2 w-2 bg-muted-foreground rounded-full animate-bounce delay-100"></div>
                      <div className="h-2 w-2 bg-muted-foreground rounded-full animate-bounce delay-200"></div>
                    </div>
                  </div>
                </div>
              )}
              <div ref={messagesEndRef} />
            </div>
          </div>
        </div>

        {/* Input Area */}
        <div className="border-t border-border bg-card p-5">
          <form onSubmit={handleSubmit} className="flex gap-3">
            <input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Type your message here..."
              onKeyDown={(e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                  e.preventDefault();
                  handleSubmit(e);
                }
              }}
              disabled={isLoading}
              className="flex-1 px-4 py-3.5 border border-input rounded-lg focus:outline-none focus:ring-2 focus:ring-ring bg-background text-foreground transition-all duration-fast hover:shadow-sm focus:shadow"
            />
            <button
              type="button"
              disabled={isLoading || !input.trim()}
              className="px-4 py-3.5 bg-gradient-to-r from-primary to-accent text-white rounded-lg hover:shadow-md disabled:opacity-50 disabled:cursor-not-allowed flex items-center shadow transition-all duration-fast active:scale-95"
              onClick={(e) => {
                e.preventDefault();
                handleSubmit(e as unknown as React.FormEvent<HTMLFormElement>);
              }}
            >
              <Send className="h-4 w-4" />
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}