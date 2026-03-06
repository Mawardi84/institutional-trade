import React from 'react';
import { TrendingUp, TrendingDown, Target, Shield } from 'lucide-react';

function SignalCard({ signal, onClick }) {
  // Handle null/undefined signal
  if (!signal) {
    return (
      <div className="signal-card signal-card--empty">
        <span className="signal-symbol">No Data</span>
      </div>
    );
  }

  const formatPrice = (price) => {
    if (!price) return '0.00';
    if (price > 1000) return price.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    if (price > 1) return price.toFixed(2);
    return price.toFixed(4);
  };

  const priceChange = signal?.indicators?.price_change || 0;
  const isPositive = priceChange >= 0;
  const signalType = signal?.signal_type?.toLowerCase() || 'neutral';

  return (
    <div className="signal-card" onClick={onClick}>
      {/* Header */}
      <div className="signal-header">
        <span className="signal-symbol">{signal?.symbol}</span>
        <span className={`signal-type ${signalType}`}>
          {signal?.signal_type}
        </span>
      </div>

      {/* Price */}
      <div className="signal-price">${formatPrice(signal?.price)}</div>
      
      {/* Change */}
      <div className={`signal-change ${isPositive ? 'positive' : 'negative'}`}>
        {isPositive ? <TrendingUp size={14} /> : <TrendingDown size={14} />}
        {' '}{isPositive ? '+' : ''}{priceChange.toFixed(2)}%
      </div>

      {/* Strength Bar */}
      <div className="signal-strength">
        <div className="strength-bar">
          <div 
            className={`strength-fill ${signalType}`}
            style={{ width: `${signal?.strength || 0}%` }}
          />
        </div>
        <span className="strength-value">
          {signal?.strength?.toFixed(0) || 0}%
        </span>
      </div>

      {/* Targets */}
      <div className="signal-targets">
        <div>
          <span className="target-label">
            <Target size={12} /> Target
          </span>
          <span className="target-value">
            ${formatPrice(signal?.target_price)}
          </span>
        </div>
        <div>
          <span className="target-label">
            <Shield size={12} /> Stop
          </span>
          <span className="target-value">
            ${formatPrice(signal?.stop_loss)}
          </span>
        </div>
      </div>
    </div>
  );
}

export default SignalCard;
