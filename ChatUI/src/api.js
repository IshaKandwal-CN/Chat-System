// API utility functions for backend communication
const API_BASE_URL = 'http://localhost:8000'; // Adjust this to match your backend URL

// Generic fetch wrapper with error handling
async function apiRequest(endpoint, options = {}) {
  const url = `${API_BASE_URL}${endpoint}`;
  const config = {
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
    ...options,
  };

  try {
    const response = await fetch(url, config);
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    return await response.json();
  } catch (error) {
    console.error(`API request failed: ${endpoint}`, error);
    throw error;
  }
}

// Threads API
export const threadsAPI = {
  // Get all threads
  getAll: () => apiRequest('/threads'),

  // Get a single thread
  getById: (threadId) => apiRequest(`/threads/${threadId}`),

  // Create a new thread
  create: (threadData) => apiRequest('/threads', {
    method: 'POST',
    body: JSON.stringify(threadData),
  }),

  // Update a thread
  update: (threadId, title) => apiRequest(`/threads/${threadId}`, {
    method: 'PUT',
    body: JSON.stringify({ title }),
  }),

  // Delete a thread
  delete: (threadId) => apiRequest(`/threads/${threadId}`, {
    method: 'DELETE',
  }),
};

// Messages API
export const messagesAPI = {
  // Get messages for a thread
  getByThread: (threadId) => apiRequest(`/threads/${threadId}/messages`),

  // Get a single message
  getById: (messageId) => apiRequest(`/messages/${messageId}`),

  // Create a new message
  create: (messageData) => apiRequest('/messages', {
    method: 'POST',
    body: JSON.stringify(messageData),
  }),

  // Get replies for a message
  getReplies: (messageId) => apiRequest(`/messages/${messageId}/replies`),
};

// Users API
export const usersAPI = {
  // Get all users
  getAll: () => apiRequest('/users'),

  // Get a single user
  getById: (userId) => apiRequest(`/users/${userId}`),

  // Create a new user
  create: (userData) => apiRequest('/users', {
    method: 'POST',
    body: JSON.stringify(userData),
  }),

  // Login with username or email
  login: (identifier) => apiRequest('/login', {
    method: 'POST',
    body: JSON.stringify(identifier),
  }),
};
