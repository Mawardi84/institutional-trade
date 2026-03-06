import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import SignalCard from '../components/SignalCard';
import Dashboard from '../pages/Dashboard';

// Test 1: SignalCard renders with positive price change
describe('SignalCard Component', () => {
  const mockSignal = {
    id: 1,
    symbol: 'BTCUSD',
    price: 45000.00,
    signal_type: 'BUY',
    strength: 75,
    target_price: 50000,
    stop_loss: 42000,
    indicators: {
      price_change: 2.5
    }
  };

  test('Test 1: SignalCard renders symbol correctly', () => {
    render(<SignalCard signal={mockSignal} />);
    expect(screen.getByText('BTCUSD')).toBeInTheDocument();
  });

  test('Test 2: SignalCard displays formatted price', () => {
    render(<SignalCard signal={mockSignal} />);
    expect(screen.getByText('$45,000.00')).toBeInTheDocument();
  });

  test('Test 3: SignalCard shows positive price change', () => {
    render(<SignalCard signal={mockSignal} />);
    expect(screen.getByText(/\+2\.50%/)).toBeInTheDocument();
  });

  test('Test 4: SignalCard displays target price', () => {
    render(<SignalCard signal={mockSignal} />);
    expect(screen.getByText('$50,000.00')).toBeInTheDocument();
  });

  test('Test 5: SignalCard displays stop loss', () => {
    render(<SignalCard signal={mockSignal} />);
    expect(screen.getByText('$42,000.00')).toBeInTheDocument();
  });

  test('Test 6: SignalCard handles click event', () => {
    const mockOnClick = jest.fn();
    render(<SignalCard signal={mockSignal} onClick={mockOnClick} />);
    fireEvent.click(screen.getByText('BTCUSD'));
    expect(mockOnClick).toHaveBeenCalled();
  });

  test('Test 7: SignalCard handles negative price change', () => {
    const negativeSignal = {
      ...mockSignal,
      indicators: { price_change: -3.2 }
    };
    render(<SignalCard signal={negativeSignal} />);
    expect(screen.getByText(/-3\.20%/)).toBeInTheDocument();
  });

  test('Test 8: SignalCard displays signal type', () => {
    render(<SignalCard signal={mockSignal} />);
    expect(screen.getByText('BUY')).toBeInTheDocument();
  });
});

// Test 9: Dashboard renders summary cards
describe('Dashboard Component', () => {
  const mockMarketData = {
    signals: [
      { id: 1, symbol: 'BTCUSD', signal_type: 'BUY', price: 45000, strength: 75, target_price: 50000, stop_loss: 42000, indicators: { price_change: 2.5 } },
      { id: 2, symbol: 'ETHUSD', signal_type: 'SELL', price: 2500, strength: 60, target_price: 2300, stop_loss: 2700, indicators: { price_change: -1.5 } }
    ],
    summary: {
      total: 2,
      buy: 1,
      sell: 1,
      neutral: 0
    }
  };

  test('Test 9: Dashboard displays total signals count', () => {
    render(<Dashboard marketData={mockMarketData} />);
    expect(screen.getByText('2')).toBeInTheDocument();
  });

  test('Test 10: Dashboard displays buy signals count', () => {
    render(<Dashboard marketData={mockMarketData} />);
    expect(screen.getAllByText('1')[0]).toBeInTheDocument();
  });
});
