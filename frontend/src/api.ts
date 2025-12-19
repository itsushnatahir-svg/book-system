import axios from 'axios';

// Create axios instance with base URL
const api = axios.create({
  baseURL: 'http://localhost:8000',
});

// Request interceptor to attach JWT token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for debugging
api.interceptors.response.use(
  (response) => {
    console.log('API Response:', response.config.method?.toUpperCase(), response.config.url, response.status);
    return response;
  },
  (error) => {
    console.error('API Error:', error.response?.status, error.response?.data);
    return Promise.reject(error);
  }
);

// Auth API
export const login = (credentials: { username: string; password: string }) =>
  api.post('/auth/login', credentials, {
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
  });

// Books API
export const getBooks = () => api.get('/books');
export const createBook = (book: { title: string; description?: string }) => api.post('/books', book);

// Reading List API
export const getReadingList = () => api.get('/reading-list');
export const addToReadingList = (item: { title: string; author: string; status: string }) =>
  api.post('/reading-list', item);
export const updateReadingListItem = (id: number, item: { status: string }) =>
  api.patch(`/reading-list/${id}`, item);
export const deleteReadingListItem = (id: number) => api.delete(`/reading-list/${id}`);

// NEW: Fixed Order API
export const addToTBR = (book: { title: string; author: string }) => api.post('/reading-list/tbr', book);
export const moveToCurrent = (id: number) => api.patch(`/reading-list/${id}/move-to-current`);
export const completeReading = (id: number) => api.patch(`/reading-list/${id}/complete`);
export const getGroupedReadingList = () => api.get('/reading-list/grouped');

// Authors API
export const getAuthorProfile = (authorId: number) => api.get(`/authors/${authorId}`);
export const getAuthorBooks = (authorId: number) => api.get(`/authors/${authorId}/books`);

// Reviews API
export const createReview = (review: { book_id: number; text: string; rating: number }) => api.post('/reviews', review);
export const updateReview = (reviewId: number, review: { text?: string; rating?: number }) => api.patch(`/reviews/${reviewId}`, review);
export const deleteReview = (reviewId: number) => api.delete(`/reviews/${reviewId}`);
export const getBookReviews = (bookId: number) => api.get(`/reviews/books/${bookId}`);

export default api;
