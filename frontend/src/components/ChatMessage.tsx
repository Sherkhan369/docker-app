import React from 'react';
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { Bot, User } from 'lucide-react';

interface ChatMessageProps {
  role: 'user' | 'assistant' | 'system';
  content: string;
  timestamp?: Date;
  avatarSrc?: string;
}

export default function ChatMessage({
  role,
  content,
  timestamp,
  avatarSrc
}: ChatMessageProps) {
  const isUser = role === 'user';
  const isSystem = role === 'system';

  const formatTime = (date?: Date) => {
    if (!date) return '';
    return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  return (
    <div className={`flex gap-3 ${isUser ? 'justify-end' : 'justify-start'}`}>
      {!isUser && (
        <Avatar className="w-8 h-8">
          <AvatarImage src={avatarSrc} alt={isSystem ? "System" : "AI Assistant"} />
          <AvatarFallback>
            {isSystem ? 'SYS' : <Bot className="w-4 h-4" />}
          </AvatarFallback>
        </Avatar>
      )}

      <div className={`max-w-[80%] rounded-lg p-4 ${
        isUser
          ? 'bg-primary text-primary-foreground rounded-br-none'
          : isSystem
            ? 'bg-destructive/10 text-destructive'
            : 'bg-muted rounded-bl-none'
      }`}>
        <div className="whitespace-pre-wrap">{content}</div>
        {timestamp && (
          <div className={`text-xs mt-1 ${
            isUser
              ? 'text-primary-foreground/70'
              : 'text-muted-foreground'
          }`}>
            {formatTime(timestamp)}
          </div>
        )}
      </div>

      {isUser && (
        <Avatar className="w-8 h-8">
          <AvatarImage src={avatarSrc} alt="User" />
          <AvatarFallback>
            <User className="w-4 h-4" />
          </AvatarFallback>
        </Avatar>
      )}
    </div>
  );
}