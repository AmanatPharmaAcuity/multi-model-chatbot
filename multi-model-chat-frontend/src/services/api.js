import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

export const sendMessage = async (message, model, conversationHistory = []) => {
  try {
    const response = await axios.post(`${API_BASE_URL}/chat`, {
      message,
      model,
      conversationHistory: conversationHistory.slice(-10),
    }, {
      timeout: 60000,
    });

    return response.data;
  } catch (error) {
    if (error.response) {
      throw new Error(error.response.data.detail || 'Server error');
    } else if (error.request) {
      throw new Error('No response from server. Is the backend running?');
    } else {
      throw new Error(error.message || 'Failed to send message');
    }
  }
};

export const getAvailableModels = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/models`);
    return response.data;
  } catch (error) {
    console.error('Error fetching models:', error);
    return [];
  }
};