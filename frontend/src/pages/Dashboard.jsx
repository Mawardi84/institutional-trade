import React from 'react';
import SignalCard from '../components/SignalCard';

function Dashboard({ marketData, onSymbolClick }) {
  // Handle null/undefined marketData with defaults
  const { signals, summary } = marketData || { signals: [], summary: {} };

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h2 className="dashboard-title">Active Trading Signals</h2>
      </div>

      {/* Summary Cards */}
      <div className="summary-cards">
        <div className="summary-card total">
          <span className="card-label">Total Signals</span>
          <span className="card-value">{summary.total || 0}</span>
        </div>
        <div className="summary-card buy">
          <span className="card-label">Buy Signals</span>
          <span className="card-value buy">{summary.buy || 0}</span>
        </div>
        <div className="summary-card sell">
          <span className="card-label">Sell Signals</span>
          <span className="card-value sell">{summary.sell || 0}</span>
        </div>
        <div className="summary-card neutral">
          <span className="card-label">Neutral</span>
          <span className="card-value">{summary.neutral || 0}</span>
        </div>
      </div>

      {/* Signals Grid */}
      <div className="signals-grid">
        {signals.map((signal) => (
          <SignalCard 
            key={signal.id} 
            signal={signal} 
            onClick={() => onSymbolClick(signal.symbol)}
          />
        ))}
      </div>
    </div>
  );
}

export default Dashboard;
