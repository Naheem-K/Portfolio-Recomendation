import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
});

export const portfolioAPI = {
  createPortfolio: (data) => apiClient.post('/portfolio/create', data),
  getPortfolio: (id) => apiClient.get(`/portfolio/${id}`),
  getUserPortfolios: (userId) => apiClient.get(`/portfolio/user/${userId}`),
};

export const recommendationsAPI = {
  generateRecommendations: (portfolioId) =>
    apiClient.post(`/recommendations/generate/${portfolioId}`),
  getRecommendations: (portfolioId) => apiClient.get(`/recommendations/${portfolioId}`),
};

export default apiClient;
