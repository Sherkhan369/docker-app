import axios from 'axios';
import { getSession } from 'next-auth/react';

interface ChatRequest {
  message: string;
  conversation_id?: string;
}

interface ChatResponse {
  response: string;
  conversation_id: string;
  task_operations?: TaskOperationResult[];
  messages?: Message[];
}

interface TaskOperationResult {
  operation: 'create' | 'read' | 'update' | 'delete' | 'complete';
  success: boolean;
  task_id: string;
  message: string;
}

interface Message {
  id: string;
  role: 'user' | 'assistant' | 'system';
  content: string;
  timestamp: string;
}

interface ConversationSummary {
  id: string;
  title: string;
  created_at: string;
  updated_at: string;
}

interface ConversationDetail {
  id: string;
  title: string;
  messages: Message[];
}

class ChatApiService {
  private baseUrl: string;
  private apiClient = axios.create();

  constructor() {
    this.baseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || 'https://sherkhanengr-todo-app.hf.space/api/v1';

    // Add interceptors for authentication
    this.apiClient.interceptors.request.use(async (config) => {
      const session = await getSession();
      const token = (session?.user as { accessToken?: string } | undefined)?.accessToken;
      if (token) {
        config.headers.Authorization = `Bearer ${token}`;
      }
      return config;
    });

    // Handle token expiration or invalid token
    this.apiClient.interceptors.response.use(
      (response) => response,
      async (error) => {
        if (error.response?.status === 401) {
          // Token might be expired, redirect to login
          window.location.href = '/auth/login';
        }
        return Promise.reject(error);
      }
    );
  }

  /**
   * Send a message to the AI chatbot
   */
  async sendMessage(userId: string, request: ChatRequest): Promise<ChatResponse> {
    try {
      const response = await this.apiClient.post<ChatResponse>(
        `${this.baseUrl}/users/${userId}/chat`,
        request
      );
      return response.data;
    } catch (error) {
      console.error('Error sending message:', error);
      throw this.handleError(error);
    }
  }

  /**
   * Get list of user's conversations
   */
  async getUserConversations(userId: string): Promise<ConversationSummary[]> {
    try {
      const response = await this.apiClient.get<ConversationSummary[]>(
        `${this.baseUrl}/users/${userId}/conversations`
      );
      return response.data;
    } catch (error) {
      console.error('Error getting conversations:', error);
      throw this.handleError(error);
    }
  }

  /**
   * Get messages in a specific conversation
   */
  async getConversationMessages(userId: string, conversationId: string): Promise<ConversationDetail> {
    try {
      const response = await this.apiClient.get<ConversationDetail>(
        `${this.baseUrl}/users/${userId}/conversations/${conversationId}`
      );
      return response.data;
    } catch (error) {
      console.error('Error getting conversation messages:', error);
      throw this.handleError(error);
    }
  }

  /**
   * Create a new conversation
   */
  async createConversation(userId: string, title?: string): Promise<ConversationSummary> {
    try {
      const response = await this.apiClient.post<ConversationSummary>(
        `${this.baseUrl}/users/${userId}/conversations`,
        { title }
      );
      return response.data;
    } catch (error) {
      console.error('Error creating conversation:', error);
      throw this.handleError(error);
    }
  }

  /**
   * Helper method to handle API errors
   */
  private handleError(error: any): Error {
    if (error.response) {
      // Server responded with error status
      const { status, data } = error.response;
      return new Error(`API Error: ${status} - ${data.detail || 'Unknown error'}`);
    } else if (error.request) {
      // Request was made but no response received
      return new Error('Network Error: Unable to reach the server');
    } else {
      // Something else happened
      return new Error(`Request Error: ${error.message}`);
    }
  }
}

export const chatApi = new ChatApiService();