import React, { useState, useEffect } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, ReferenceLine } from 'recharts';
import { ArrowLeft, TrendingUp, TrendingDown, Target, Shield } from 'lucide-react';
import api from '../services/api';

// Helper function to get indicator color based on value
function getIndicatorColor(value, overbought = 70, oversold = 30, isDiff = false) {
  if (value === undefined || value === null) return '';
  if (isDiff) {
    return value >= 0 ? 'buy' : 'sell';
  }
  if (value <= oversold) return 'buy';
  if (value >= overbought) return 'sell';
  return 'neutral';
}

function SignalDetail({ symbol, onBack }) {
  const [signal, setSignal] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadSignalData();
  }, [symbol]);

  const loadSignalData = async () => {
    setLoading(true);
    try {
      const [signalData, historyData] = await Promise.all([
        api.getSingleSignal(symbol),
        api.getSignalHistory(symbol, 30)
      ]);
      setSignal(signalData);
      setHistory(historyData);
    } catch (error) {
      console.error('Error loading signal data:', error);
    } finally {
      setLoading(false);
    }
  };

  const formatPrice = (price) => {
    if (!price) return '0.00';
    if (price > 1000) return price.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    if (price > 1) return price.toFixed(2);
    return price.toFixed(4);
  };

  const formatIndicator = (value, decimals = 2) => {
    if (value === undefined || value === null) return '-';
    return value.toFixed(decimals);
  };

  if (loading) {
    return (
      <div className="signal-detail">
        <p>Loading signal details...</p>
      </div>
    );
  }

  const priceChange = signal?.indicators?.price_change || 0;
  const isPositive = priceChange >= 0;

  return (
    <div className="signal-detail">
      {/* Header */}
      <div className="detail-header">
        <button className="back-button" onClick={onBack}>
          <ArrowLeft size={20} />
          Back
        </button>
        <h2 className="detail-title">{symbol} - Signal Details</h2>
      </div>

      {/* Price Section */}
      <div className="detail-price-section">
        <div className="price-display">
          <span className="current-price">${formatPrice(signal?.price)}</span>
          <span className={`price-change ${isPositive ? 'positive' : 'negative'}`}>
            {isPositive ? <TrendingUp size={16} /> : <TrendingDown size={16} />}
            {isPositive ? '+' : ''}{formatPrice(priceChange)}%
          </span>
        </div>

        <div style={{ display: 'flex', gap: '24px', marginTop: '16px' }}>
          <div className="signal-targets" style={{ borderTop: 'none', paddingTop: 0 }}>
            <span className="target-label">
              <Target size={16} style={{ marginRight: '8px' }} />
              Target
            </span>
            <span className="target-value">
              ${formatPrice(signal?.target_price)}
            </span>
          </div>
          <div className="signal-targets" style={{ borderTop: 'none', paddingTop: 0 }}>
            <span className="target-label">
              <Shield size={16} style={{ marginRight: '8px' }} />
              Stop Loss
            </span>
            <span className="target-value">
              ${formatPrice(signal?.stop_loss)}
            </span>
          </div>
        </div>
      </div>

      {/* Signal Type and Strength */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: '16px' }}>
        <div className="indicator-card">
          <div className="indicator-name">Signal Type</div>
          <div className={`indicator-value ${signal?.signal_type?.toLowerCase()}`}>
            {signal?.signal_type}
          </div>
        </div>
        <div className="indicator-card">
          <div className="indicator-name">Signal Strength</div>
          <div className="indicator-value">
            {formatIndicator(signal?.strength, 0)}%
          </div>
        </div>
      </div>

      {/* Indicators Grid */}
      <div className="indicators-section">
        <h3 className="indicators-title">Technical Indicators</h3>
        <div className="indicators-grid">
          <div className="indicator-card">
            <div className="indicator-name">RSI (14)</div>
            <div className={`indicator-value ${getIndicatorColor(signal?.indicators?.rsi, 70, 30)}`}>
              {formatIndicator(signal?.indicators?.rsi)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">MACD</div>
            <div className={`indicator-value ${getIndicatorColor(signal?.indicators?.macd, 0, 0, true)}`}>
              {formatIndicator(signal?.indicators?.macd)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">MACD Signal</div>
            <div className="indicator-value">
              {formatIndicator(signal?.indicators?.macd_signal)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">SMA 20</div>
            <div className="indicator-value">
              ${formatPrice(signal?.indicators?.sma_20)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">SMA 50</div>
            <div className="indicator-value">
              ${formatPrice(signal?.indicators?.sma_50)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">EMA 12</div>
            <div className="indicator-value">
              ${formatPrice(signal?.indicators?.ema_12)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">EMA 26</div>
            <div className="indicator-value">
              ${formatPrice(signal?.indicators?.ema_26)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">ATR</div>
            <div className="indicator-value">
              {formatIndicator(signal?.indicators?.atr)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">Stochastic %K</div>
            <div className={`indicator-value ${getIndicatorColor(signal?.indicators?.stochastic_k, 80, 20)}`}>
              {formatIndicator(signal?.indicators?.stochastic_k)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">Stochastic %D</div>
            <div className="indicator-value">
              {formatIndicator(signal?.indicators?.stochastic_d)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">BB Upper</div>
            <div className="indicator-value">
              ${formatPrice(signal?.indicators?.bb_upper)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">BB Middle</div>
            <div className="indicator-value">
              ${formatPrice(signal?.indicators?.bb_middle)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">BB Lower</div>
            <div className="indicator-value">
              ${formatPrice(signal?.indicators?.bb_lower)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">OBV</div>
            <div className="indicator-value">
              {formatIndicator(signal?.indicators?.obv, 0)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">VWAP</div>
            <div className="indicator-value">
              ${formatPrice(signal?.indicators?.vwap)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">ADX</div>
            <div className={`indicator-value ${getIndicatorColor(signal?.indicators?.adx, 25, 20)}`}>
              {formatIndicator(signal?.indicators?.adx)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">+DI</div>
            <div className={`indicator-value ${signal?.indicators?.plus_di > signal?.indicators?.minus_di ? 'buy' : 'sell'}`}>
              {formatIndicator(signal?.indicators?.plus_di)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">-DI</div>
            <div className={`indicator-value ${signal?.indicators?.minus_di > signal?.indicators?.plus_di ? 'sell' : 'buy'}`}>
              {formatIndicator(signal?.indicators?.minus_di)}
            </div>
          </div>
          <div className="indicator-card">
            <div className="indicator-name">CCI</div>
            <div className={`indicator-value ${getIndicatorColor(signal?.indicators?.cci, 100, -100)}`}>
              {formatIndicator(signal?.indicators?.cci)}
            </div>
          </div>
        </div>
      </div>

      {/* Chart */}
      {history.length > 0 && (
        <div className="chart-section">
          <h3 className="chart-title">Signal History - Last 30 Days</h3>
          <div className="chart-container">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={history}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis 
                  dataKey="timestamp" 
                  stroke="#64748b"
                  tick={{ fill: '#94a3b8', fontSize: 12 }}
                  tickFormatter={(value) => new Date(value).toLocaleDateString()}
                />
                <YAxis 
                  stroke="#64748b"
                  tick={{ fill: '#94a3b8', fontSize: 12 }}
                  domain={['auto', 'auto']}
                />
                <Tooltip 
                  contentStyle={{ 
                    backgroundColor: '#1e293b', 
                    border: '1px solid #334155',
                    borderRadius: '8px',
                    color: '#f8fafc'
                  }}
                  labelStyle={{ color: '#94a3b8' }}
                />
                <Line 
                  type="monotone" 
                  dataKey="strength" 
                  stroke="#60a5fa" 
                  strokeWidth={2}
                  dot={false}
                  name="Signal Strength"
                />
                <ReferenceLine y={50} stroke="#64748b" strokeDasharray="3 3" />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      )}
    </div>
  );
}

export default SignalDetail;
