"""
Signal Generator Module
Generate and manage trading signals
"""

import random
import time
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict


@dataclass
class TradingSignal:
    """Trading signal data model"""
    id: str
    symbol: str
    signal_type: str  # BUY, SELL, NEUTRAL
    strength: float  # 0-100
    price: float
    target_price: Optional[float]
    stop_loss: Optional[float]
    indicators: Dict[str, float]
    timestamp: str
    status: str  # ACTIVE, CLOSED


def generate_mock_price_data(symbol: str, days: int = 100) -> Dict:
    """
    Generate mock price data for simulation
    
    Args:
        symbol: Trading symbol
        days: Number of days of data
    
    Returns:
        Dictionary with price data
    """
    # Base prices for different symbols
    base_prices = {
        'BTCUSD': 45000,
        'ETHUSD': 2500,
        'AAPL': 180,
        'GOOGL': 140,
        'TSLA': 250,
        'EURUSD': 1.08,
        'GBPUSD': 1.27,
        'USDJPY': 148
    }
    
    base_price = base_prices.get(symbol, 100)
    
    # Generate random walk prices
    close = [base_price]
    high = [base_price * 1.02]
    low = [base_price * 0.98]
    open_price = [base_price]
    volume = [random.randint(1000000, 10000000)]
    
    for _ in range(days - 1):
        change = random.uniform(-0.03, 0.03)
        new_price = close[-1] * (1 + change)
        close.append(new_price)
        
        high.append(new_price * random.uniform(1.0, 1.05))
        low.append(new_price * random.uniform(0.95, 1.0))
        open_price.append(close[-2])
        volume.append(random.randint(1000000, 10000000))
    
    return {
        'symbol': symbol,
        'open': open_price,
        'high': high,
        'low': low,
        'close': close,
        'volume': volume,
        'timestamps': [(datetime.now() - timedelta(days=days-i)).isoformat() for i in range(days)]
    }


def generate_signal(symbol: str, price_data: Dict) -> TradingSignal:
    """
    Generate trading signal for a symbol
    
    Args:
        symbol: Trading symbol
        price_data: Price data dictionary
    
    Returns:
        TradingSignal object
    """
    from services.indicators import calculate_all_indicators
    
    # Calculate indicators
    indicators = calculate_all_indicators(price_data)
    
    # Determine signal type
    signal_type = indicators.get('signal', 'NEUTRAL')
    
    # Calculate strength based on indicator consensus
    strength = calculate_signal_strength(indicators, signal_type)
    
    # Calculate target and stop loss
    current_price = indicators.get('current_price', 0)
    atr = indicators.get('atr', current_price * 0.02)
    
    if signal_type == 'BUY':
        target_price = current_price + (atr * 2)
        stop_loss = current_price - (atr * 1.5)
    elif signal_type == 'SELL':
        target_price = current_price - (atr * 2)
        stop_loss = current_price + (atr * 1.5)
    else:
        target_price = None
        stop_loss = None
    
    # Create signal
    signal = TradingSignal(
        id=f"SIG-{symbol}-{int(time.time())}",
        symbol=symbol,
        signal_type=signal_type,
        strength=strength,
        price=current_price,
        target_price=target_price,
        stop_loss=stop_loss,
        indicators=indicators,
        timestamp=datetime.now().isoformat(),
        status='ACTIVE'
    )
    
    return signal


def calculate_signal_strength(indicators: Dict, signal_type: str) -> float:
    """
    Calculate signal strength (0-100)
    
    Args:
        indicators: Indicator values
        signal_type: Signal type
    
    Returns:
        Strength value
    """
    strength = 50.0  # Base strength
    
    # RSI contribution
    rsi = indicators.get('rsi', 50)
    if signal_type == 'BUY' and rsi < 30:
        strength += 15
    elif signal_type == 'SELL' and rsi > 70:
        strength += 15
    
    # MACD contribution
    macd = indicators.get('macd', 0)
    macd_signal = indicators.get('macd_signal', 0)
    if signal_type == 'BUY' and macd > macd_signal:
        strength += 15
    elif signal_type == 'SELL' and macd < macd_signal:
        strength += 15
    
    # Stochastic contribution
    stoch_k = indicators.get('stochastic_k', 50)
    if signal_type == 'BUY' and stoch_k < 20:
        strength += 10
    elif signal_type == 'SELL' and stoch_k > 80:
        strength += 10
    
    # Price position in Bollinger Bands
    bb_lower = indicators.get('bb_lower', 0)
    bb_upper = indicators.get('bb_upper', 0)
    current_price = indicators.get('current_price', 0)
    
    if bb_upper > bb_lower:
        if signal_type == 'BUY' and current_price < bb_lower + (bb_upper - bb_lower) * 0.2:
            strength += 10
        elif signal_type == 'SELL' and current_price > bb_upper - (bb_upper - bb_lower) * 0.2:
            strength += 10
    
    return min(100, max(0, strength))


def generate_signals_for_symbols(symbols: List[str]) -> List[TradingSignal]:
    """
    Generate signals for multiple symbols
    
    Args:
        symbols: List of trading symbols
    
    Returns:
        List of TradingSignal objects
    """
    signals = []
    
    for symbol in symbols:
        price_data = generate_mock_price_data(symbol)
        signal = generate_signal(symbol, price_data)
        signals.append(signal)
    
    return signals


def get_signal_history(symbol: str, days: int = 30) -> List[Dict]:
    """
    Get historical signal data for a symbol
    
    Args:
        symbol: Trading symbol
        days: Number of days
    
    Returns:
        List of historical signals
    """
    history = []
    price_data = generate_mock_price_data(symbol, days)
    
    for i in range(0, days, 5):  # Every 5 days
        subset_data = {
            'open': price_data['open'][:i+1] if i > 0 else price_data['open'][:1],
            'high': price_data['high'][:i+1] if i > 0 else price_data['high'][:1],
            'low': price_data['low'][:i+1] if i > 0 else price_data['low'][:1],
            'close': price_data['close'][:i+1] if i > 0 else price_data['close'][:1],
            'volume': price_data['volume'][:i+1] if i > 0 else price_data['volume'][:1]
        }
        
        if len(subset_data['close']) >= 20:
            signal = generate_signal(symbol, subset_data)
            history.append(asdict(signal))
    
    return history
