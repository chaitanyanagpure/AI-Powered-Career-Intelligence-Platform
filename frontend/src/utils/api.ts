import axios from 'axios';

// Create Axios client pointing to the backend FastAPI port
const API = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000',
  timeout: 60000, // Large timeout for AI analysis responses
});

// Request interceptor to append JWT token
API.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle unauth errors
API.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response && error.response.status === 401) {
      const token = localStorage.getItem('access_token');
      if (token) {
        localStorage.removeItem('access_token');
        // Redirect to root page so the client-side authentication card can load
        if (window.location.pathname !== '/') {
          window.location.href = '/';
        } else {
          // If already on root path, reload the page to clear any existing states
          window.location.reload();
        }
      }
    }
    return Promise.reject(error);
  }
);

export default API;
