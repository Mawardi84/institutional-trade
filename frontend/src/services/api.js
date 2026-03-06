// API Service for connecting to Python backend

// Use environment variable or fallback to /api
const API_BASE_URL = import.meta.env.VITE_API_URL || '/api';

export const api = {
  // Get all signals for multiple symbols
  async getSignals(symbols = []) {
    try {
      const response = await fetch(`${API_BASE_URL}/signals`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ symbols }),
      });
      if (!response.ok) throw new Error('Failed to fetch signals');
      return await response.json();
    } catch (error) {
      console.error('Error fetching signals:', error);
      return [];
    }
  },

  // Get single signal for a symbol
  async getSingleSignal(symbol) {
    try {
      const response = await fetch(`${API_BASE_URL}/signal/${symbol}`);
      if (!response.ok) throw new Error('Failed to fetch signal');
      return await response.json();
    } catch (error) {
      console.error('Error fetching signal:', error);
      return null;
    }
  },

  // Get market overview
  async getMarketOverview() {
    try {
      const response = await fetch(`${API_BASE_URL}/market/overview`);
      if (!response.ok) throw new Error('Failed to fetch market overview');
      return await response.json();
    } catch (error) {
      console.error('Error fetching market overview:', error);
      return null;
    }
  },

  // Get signal history
  async getSignalHistory(symbol, days = 30) {
    try {
      const response = await fetch(`${API_BASE_URL}/signal/${symbol}/history?days=${days}`);
      if (!response.ok) throw new Error('Failed to fetch history');
      return await response.json();
    } catch (error) {
      console.error('Error fetching history:', error);
      return [];
    }
  },

  // Get available symbols
  async getSymbols() {
    try {
      const response = await fetch(`${API_BASE_URL}/symbols`);
      if (!response.ok) throw new Error('Failed to fetch symbols');
      return await response.json();
    } catch (error) {
      console.error('Error fetching symbols:', error);
      return { symbols: [] };
    }
  },

  // Calculate indicators
  async getIndicators(priceData, symbol = 'DEFAULT') {
    try {
      const response = await fetch(`${API_BASE_URL}/indicators?symbol=${symbol}`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(priceData),
      });
      if (!response.ok) throw new Error('Failed to calculate indicators');
      return await response.json();
    } catch (error) {
      console.error('Error calculating indicators:', error);
      return null;
    }
  },

  // Health check
  async healthCheck() {
    try {
      const response = await fetch(`${API_BASE_URL}/health`);
      return response.ok;
    } catch {
      return false;
    }
  }
};

export default api;
