import React, { useState, useEffect } from 'react';
import Dashboard from './pages/Dashboard';
import SignalDetail from './pages/SignalDetail';
import { Activity, TrendingUp, TrendingDown, Minus } from 'lucide-react';
import api from './services/api';
import './App.css';

function App() {
  const [currentPage, setCurrentPage] = useState('dashboard');
  const [selectedSymbol, setSelectedSymbol] = useState(null);
  const [marketData, setMarketData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadMarketData();
    // Refresh data every 30 seconds
    const interval = setInterval(loadMarketData, 30000);
    return () => clearInterval(interval);
  }, []);

  const loadMarketData = async () => {
    try {
      const data = await api.getMarketOverview();
      if (data) {
        setMarketData(data);
      }
    } catch (error) {
      console.error('Error loading market data:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSymbolClick = (symbol) => {
    setSelectedSymbol(symbol);
    setCurrentPage('detail');
  };

  const handleBack = () => {
    setCurrentPage('dashboard');
    setSelectedSymbol(null);
  };

  const getSentimentIcon = () => {
    if (!marketData?.summary) return <Minus size={20} />;
    const { market_sentiment } = marketData.summary;
    if (market_sentiment === 'BULLISH') return <TrendingUp size={20} />;
    if (market_sentiment === 'BEARISH') return <TrendingDown size={20} />;
    return <Minus size={20} />;
  };

  const getSentimentColor = () => {
    if (!marketData?.summary) return '#64748b';
    const { market_sentiment } = marketData.summary;
    if (market_sentiment === 'BULLISH') return '#22c55e';
    if (market_sentiment === 'BEARISH') return '#ef4444';
    return '#64748b';
  };

  if (loading) {
    return (
      <div className="app-loading">
        <Activity size={48} className="loading-icon" />
        <p>Loading Trading Signals...</p>
      </div>
    );
  }

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-left">
          <Activity size={28} />
          <h1>Trading Signal Monitor</h1>
        </div>
        <div className="header-right">
          {marketData?.summary && (
            <div className="market-sentiment">
              <span className="sentiment-label">Market:</span>
              <span 
                className="sentiment-value" 
                style={{ color: getSentimentColor() }}
              >
                {getSentimentIcon()}
                {marketData.summary.market_sentiment}
              </span>
            </div>
          )}
        </div>
      </header>

      <main className="app-main">
        {currentPage === 'dashboard' ? (
          <Dashboard 
            marketData={marketData} 
            onSymbolClick={handleSymbolClick}
          />
        ) : (
          <SignalDetail 
            symbol={selectedSymbol} 
            onBack={handleBack}
          />
        )}
      </main>

      <footer className="app-footer">
        <p>Trading Signal Monitor © 2024 | Data refreshes every 30 seconds</p>
      </footer>
    </div>
  );
}

export default App;
