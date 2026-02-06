import { CreateTaskData, Task, User, AuthResponse } from '@/types';

// [Task]: T039a, T047
// [From]: specs/001-fullstack-todo-auth/spec.md FR-004, FR-007 (task creation/edit flows), FR-016 (error handling)

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'https://sherkhanengr-todo-app.hf.space';

class ApiService {
  private getToken(): string | null {
    if (typeof window !== 'undefined') {
      return localStorage.getItem('access_token');
    }
    return null;
  }

  private getAuthHeaders(): HeadersInit {
    const token = this.getToken();
    return {
      'Content-Type': 'application/json',
      ...(token && { 'Authorization': `Bearer ${token}` }),
    };
  }

  private async handleResponse<T>(response: Response, originalRequest: {method: string, url: string, body?: any}): Promise<T> {
    if (!response.ok) {
      // If we get a 401, try to refresh the token first
      if (response.status === 401) {
        // Attempt to refresh the token
        const refreshToken = typeof window !== 'undefined' ? localStorage.getItem('refresh_token') : null;
        if (refreshToken) {
          try {
            const refreshResponse = await fetch(`${API_BASE_URL}/api/v1/auth/refresh`, {
              method: 'POST',
              headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${refreshToken}`,
              },
            });

            if (refreshResponse.ok) {
              const refreshData = await refreshResponse.json();

              // Store the new tokens
              if (typeof window !== 'undefined') {
                localStorage.setItem('access_token', refreshData.access_token);
                if (refreshData.refresh_token) {
                  localStorage.setItem('refresh_token', refreshData.refresh_token);
                }

                // Dispatch a custom event to notify all listeners about the auth change
                window.dispatchEvent(new CustomEvent('authChanged'));
              }

              // Retry the original request with the new token
              const retryResponse = await fetch(originalRequest.url, {
                method: originalRequest.method,
                headers: {
                  'Content-Type': 'application/json',
                  'Authorization': `Bearer ${refreshData.access_token}`,
                },
                body: originalRequest.body ? JSON.stringify(originalRequest.body) : undefined
              });

              if (!retryResponse.ok) {
                const errorBody = await retryResponse.text();
                let errorData: any;
                try {
                  errorData = JSON.parse(errorBody);
                } catch {
                  errorData = {
                    error: 'Request Error',
                    message: `HTTP ${retryResponse.status}: ${retryResponse.statusText}`,
                    status_code: retryResponse.status
                  };
                }
                throw new Error(errorData.detail || errorData.message || `HTTP ${retryResponse.status}: Request failed`);
              }

              // Handle empty response for DELETE requests
              if (retryResponse.status === 204) {
                return undefined as unknown as T;
              }

              return retryResponse.json();
            }
          } catch (refreshError) {
            console.error('Token refresh failed:', refreshError);
            // If refresh fails, proceed with the original error
          }
        }
      }

      const errorBody = await response.text();
      let errorData: any;

      try {
        errorData = JSON.parse(errorBody);
      } catch {
        // If response is not JSON, create a generic error
        errorData = {
          error: 'Request Error',
          message: `HTTP ${response.status}: ${response.statusText}`,
          status_code: response.status
        };
      }

      // Throw a more detailed error
      throw new Error(errorData.detail || errorData.message || `HTTP ${response.status}: Request failed`);
    }

    // Handle empty response for DELETE requests
    if (response.status === 204) {
      return undefined as unknown as T;
    }

    return response.json();
  }

  // Task API methods
  async getTasks(): Promise<Task[]> {
    const url = `${API_BASE_URL}/api/v1/tasks`;
    const options = {
      method: 'GET',
      headers: this.getAuthHeaders(),
    };
    const response = await fetch(url, options);

    return this.handleResponse<Task[]>(response, {method: 'GET', url});
  }

  async createTask(taskData: CreateTaskData): Promise<Task> {
    const url = `${API_BASE_URL}/api/v1/tasks`;
    const options = {
      method: 'POST',
      headers: this.getAuthHeaders(),
      body: JSON.stringify(taskData),
    };
    const response = await fetch(url, options);

    return this.handleResponse<Task>(response, {method: 'POST', url, body: taskData});
  }

  async updateTask(taskId: string, taskData: Partial<Task>): Promise<Task> {
    const url = `${API_BASE_URL}/api/v1/tasks/${taskId}`;
    const options = {
      method: 'PUT',
      headers: this.getAuthHeaders(),
      body: JSON.stringify(taskData),
    };
    const response = await fetch(url, options);

    return this.handleResponse<Task>(response, {method: 'PUT', url, body: taskData});
  }

  async deleteTask(taskId: string): Promise<void> {
    const url = `${API_BASE_URL}/api/v1/tasks/${taskId}`;
    const options = {
      method: 'DELETE',
      headers: this.getAuthHeaders(),
    };
    const response = await fetch(url, options);

    return this.handleResponse<void>(response, {method: 'DELETE', url});
  }

  async toggleTaskCompletion(taskId: string): Promise<Task> {
    const url = `${API_BASE_URL}/api/v1/tasks/${taskId}/toggle`;
    const options = {
      method: 'PATCH',
      headers: this.getAuthHeaders(),
    };
    const response = await fetch(url, options);

    return this.handleResponse<Task>(response, {method: 'PATCH', url});
  }

  // User API methods
  async getCurrentUser(): Promise<User> {
    const url = `${API_BASE_URL}/api/v1/auth/me`;
    const options = {
      method: 'GET',
      headers: this.getAuthHeaders(),
    };
    const response = await fetch(url, options);

    return this.handleResponse<User>(response, {method: 'GET', url});
  }

  async getTaskStatistics(): Promise<any> {
    const url = `${API_BASE_URL}/api/v1/tasks/statistics`;
    const options = {
      method: 'GET',
      headers: this.getAuthHeaders(),
    };
    const response = await fetch(url, options);

    return this.handleResponse<any>(response, {method: 'GET', url});
  }
}

export const apiService = new ApiService();