"""
Trading Indicators Module
Mathematical calculations for technical analysis indicators
"""

import numpy as np
from typing import List, Dict


def calculate_sma(prices: List[float], period: int) -> float:
    """
    Calculate Simple Moving Average
    
    Args:
        prices: List of closing prices
        period: Number of periods for SMA
    
    Returns:
        SMA value
    """
    if len(prices) < period:
        return 0.0  # Return 0 when insufficient data for SMA
    return float(np.mean(prices[-period:]))


def calculate_ema(prices: List[float], period: int) -> float:
    """
    Calculate Exponential Moving Average
    
    Args:
        prices: List of closing prices
        period: Number of periods for EMA
    
    Returns:
        EMA value
    """
    if len(prices) < period:
        return 0.0  # Return 0 when insufficient data for EMA
    
    multiplier = 2 / (period + 1)
    ema = prices[0]
    
    for price in prices[1:]:
        ema = (price - ema) * multiplier + ema
    
    return float(ema)


def calculate_rsi(prices: List[float], period: int = 14) -> float:
    """
    Calculate Relative Strength Index
    
    Args:
        prices: List of closing prices
        period: Number of periods (default 14)
    
    Returns:
        RSI value (0-100)
    """
    if len(prices) < period + 1:
        return 50.0  # Neutral
    
    deltas = np.diff(prices)
    gains = np.where(deltas > 0, deltas, 0)
    losses = np.where(deltas < 0, -deltas, 0)
    
    avg_gain = np.mean(gains[-period:])
    avg_loss = np.mean(losses[-period:])
    
    if avg_loss == 0:
        return 100.0
    
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    
    return float(rsi)


def calculate_macd(prices: List[float], 
                  fast_period: int = 12, 
                  slow_period: int = 26, 
                  signal_period: int = 9) -> Dict[str, float]:
    """
    Calculate MACD (Moving Average Convergence Divergence)
    
    Args:
        prices: List of closing prices
        fast_period: Fast EMA period
        slow_period: Slow EMA period
        signal_period: Signal line period
    
    Returns:
        Dictionary with MACD line, signal line, and histogram
    """
    if len(prices) < slow_period:
        return {"macd": 0.0, "signal": 0.0, "histogram": 0.0}
    
    # Calculate EMAs
    ema_fast = calculate_ema(prices, fast_period)
    ema_slow = calculate_ema(prices, slow_period)
    
    # MACD line
    macd_line = ema_fast - ema_slow
    
    # Calculate signal line using EMA of MACD values
    # Generate MACD values for the signal period
    macd_values = []
    for i in range(max(0, len(prices) - signal_period), len(prices)):
        subset = prices[:i+1]
        if len(subset) >= slow_period:
            fast_ema = calculate_ema(subset, fast_period)
            slow_ema = calculate_ema(subset, slow_period)
            macd_values.append(fast_ema - slow_ema)
    
    if len(macd_values) >= signal_period:
        signal_line = calculate_ema(macd_values, signal_period)
    else:
        signal_line = macd_line * 0.9  # Fallback approximation
    
    histogram = macd_line - signal_line
    
    return {
        "macd": float(macd_line),
        "signal": float(signal_line),
        "histogram": float(histogram)
    }


def calculate_bollinger_bands(prices: List[float], period: int = 20, std_dev: int = 2) -> Dict[str, float]:
    """
    Calculate Bollinger Bands
    
    Args:
        prices: List of closing prices
        period: Number of periods
        std_dev: Number of standard deviations
    
    Returns:
        Dictionary with upper, middle, and lower bands
    """
    if len(prices) < period:
        mean = float(np.mean(prices)) if prices else 0.0
        return {"upper": mean, "middle": mean, "lower": mean}
    
    recent_prices = prices[-period:]
    middle = np.mean(recent_prices)
    std = np.std(recent_prices)
    
    return {
        "upper": float(middle + std_dev * std),
        "middle": float(middle),
        "lower": float(middle - std_dev * std)
    }


def calculate_stochastic(high: List[float], 
                        low: List[float], 
                        close: List[float], 
                        period: int = 14) -> Dict[str, float]:
    """
    Calculate Stochastic Oscillator
    
    Args:
        high: List of high prices
        low: List of low prices
        close: List of closing prices
        period: Number of periods
    
    Returns:
        Dictionary with %K and %D values
    """
    if len(close) < period:
        return {"k": 50.0, "d": 50.0}
    
    recent_high = max(high[-period:])
    recent_low = min(low[-period:])
    current_close = close[-1]
    
    if recent_high == recent_low:
        k = 50.0
    else:
        k = ((current_close - recent_low) / (recent_high - recent_low)) * 100
    
    # Calculate %D as 3-period SMA of %K
    k_values = []
    for i in range(max(0, len(close) - period), len(close)):
        high_i = max(high[max(0, i - period + 1):i + 1]) if i >= period - 1 else max(high[:i + 1])
        low_i = min(low[max(0, i - period + 1):i + 1]) if i >= period - 1 else min(low[:i + 1])
        close_i = close[i]
        if high_i > low_i:
            k_i = ((close_i - low_i) / (high_i - low_i)) * 100
        else:
            k_i = 50.0
        k_values.append(k_i)
    
    if len(k_values) >= 3:
        d = np.mean(k_values[-3:])
    else:
        d = np.mean(k_values) if k_values else 50.0
    
    return {"k": float(k), "d": float(d)}


def calculate_atr(high: List[float], 
                  low: List[float], 
                  close: List[float], 
                  period: int = 14) -> float:
    """
    Calculate Average True Range
    
    Args:
        high: List of high prices
        low: List of low prices
        close: List of closing prices
        period: Number of periods
    
    Returns:
        ATR value
    """
    if len(close) < 2:
        return 0.0
    
    true_ranges = []
    for i in range(1, len(close)):
        tr = max(
            high[i] - low[i],
            abs(high[i] - close[i-1]),
            abs(low[i] - close[i-1])
        )
        true_ranges.append(tr)
    
    if not true_ranges:
        return 0.0
    
    if len(true_ranges) < period:
        return float(np.mean(true_ranges)) if true_ranges else 0.0
    
    return float(np.mean(true_ranges[-period:]))


def calculate_obv(close: List[float], volume: List[float]) -> float:
    """
    Calculate On-Balance Volume
    
    Args:
        close: List of closing prices
        volume: List of volume values
    
    Returns:
        OBV value
    """
    if len(close) < 2 or len(volume) < 2:
        return float(volume[0]) if volume else 0.0
    
    obv = volume[0]
    for i in range(1, len(close)):
        if close[i] > close[i-1]:
            obv += volume[i]
        elif close[i] < close[i-1]:
            obv -= volume[i]
    
    return float(obv)


def calculate_vwap(high: List[float], 
                   low: List[float], 
                   close: List[float], 
                   volume: List[float]) -> float:
    """
    Calculate Volume Weighted Average Price
    
    Args:
        high: List of high prices
        low: List of low prices
        close: List of closing prices
        volume: List of volume values
    
    Returns:
        VWAP value
    """
    if len(close) < 1 or len(volume) < 1:
        return 0.0
    
    # Calculate typical price for each period
    typical_prices = [(high[i] + low[i] + close[i]) / 3 for i in range(len(close))]
    
    # Calculate VWAP
    cumulative_tpv = 0.0  # Cumulative typical price * volume
    cumulative_volume = 0.0
    
    for i in range(len(typical_prices)):
        cumulative_tpv += typical_prices[i] * volume[i]
        cumulative_volume += volume[i]
    
    if cumulative_volume == 0:
        return float(typical_prices[-1]) if typical_prices else 0.0
    
    return float(cumulative_tpv / cumulative_volume)


def calculate_adx(high: List[float], 
                  low: List[float], 
                  close: List[float], 
                  period: int = 14) -> Dict[str, float]:
    """
    Calculate Average Directional Index
    
    Args:
        high: List of high prices
        low: List of low prices
        close: List of closing prices
        period: Number of periods (default 14)
    
    Returns:
        Dictionary with ADX, +DI, and -DI values
    """
    if len(close) < period + 1:
        return {"adx": 0.0, "plus_di": 0.0, "minus_di": 0.0}
    
    # Calculate True Range and Directional Movement
    plus_dm = []  # Plus Directional Movement
    minus_dm = []  # Minus Directional Movement
    tr = []  # True Range
    
    for i in range(1, len(close)):
        high_diff = high[i] - high[i-1]
        low_diff = low[i-1] - low[i]
        
        # Plus DM
        if high_diff > low_diff and high_diff > 0:
            plus_dm.append(high_diff)
        else:
            plus_dm.append(0)
        
        # Minus DM
        if low_diff > high_diff and low_diff > 0:
            minus_dm.append(low_diff)
        else:
            minus_dm.append(0)
        
        # True Range
        tr_value = max(
            high[i] - low[i],
            abs(high[i] - close[i-1]),
            abs(low[i] - close[i-1])
        )
        tr.append(tr_value)
    
    if len(tr) < period:
        return {"adx": 0.0, "plus_di": 0.0, "minus_di": 0.0}
    
    # Calculate smoothed values
    atr = calculate_atr(high, low, close, period)
    
    # Sum of DM values over period
    plus_dm_sum = sum(plus_dm[-period:])
    minus_dm_sum = sum(minus_dm[-period:])
    tr_sum = sum(tr[-period:])
    
    if tr_sum == 0:
        return {"adx": 0.0, "plus_di": 0.0, "minus_di": 0.0}
    
    # Calculate +DI and -DI
    plus_di = (plus_dm_sum / tr_sum) * 100
    minus_di = (minus_dm_sum / tr_sum) * 100
    
    # Calculate DX
    di_sum = plus_di + minus_di
    if di_sum == 0:
        dx = 0
    else:
        dx = (abs(plus_di - minus_di) / di_sum) * 100
    
    # Calculate ADX (simplified - using DX as approximation)
    adx = dx  # In a full implementation, this would be smoothed over multiple periods
    
    return {
        "adx": float(adx),
        "plus_di": float(plus_di),
        "minus_di": float(minus_di)
    }


def calculate_cci(high: List[float], 
                  low: List[float], 
                  close: List[float], 
                  period: int = 20) -> float:
    """
    Calculate Commodity Channel Index
    
    Args:
        high: List of high prices
        low: List of low prices
        close: List of closing prices
        period: Number of periods (default 20)
    
    Returns:
        CCI value
    """
    if len(close) < period:
        return 0.0
    
    # Calculate Typical Price
    typical_prices = [(high[i] + low[i] + close[i]) / 3 for i in range(len(close))]
    
    # Calculate SMA of Typical Price
    sma_tp = np.mean(typical_prices[-period:])
    
    # Calculate Mean Deviation
    deviations = [abs(typical_prices[i] - sma_tp) for i in range(len(typical_prices) - period, len(typical_prices))]
    mean_deviation = np.mean(deviations) if deviations else 0.0
    
    # Calculate CCI
    if mean_deviation == 0:
        return 0.0
    
    cci = (typical_prices[-1] - sma_tp) / (0.015 * mean_deviation)
    
    return float(cci)


def generate_signal(indicators: Dict[str, float]) -> str:
    """
    Generate trading signal based on indicators
    
    Args:
        indicators: Dictionary of indicator values
    
    Returns:
        Signal: 'BUY', 'SELL', or 'NEUTRAL'
    """
    buy_signals = 0
    sell_signals = 0
    
    # RSI
    if 'rsi' in indicators:
        if indicators['rsi'] < 30:
            buy_signals += 1
        elif indicators['rsi'] > 70:
            sell_signals += 1
    
    # MACD
    if 'macd' in indicators and 'macd_signal' in indicators:
        if indicators['macd'] > indicators['macd_signal']:
            buy_signals += 1
        elif indicators['macd'] < indicators['macd_signal']:
            sell_signals += 1
    
    # Stochastic
    if 'stochastic_k' in indicators and 'stochastic_d' in indicators:
        if indicators['stochastic_k'] < 20:
            buy_signals += 1
        elif indicators['stochastic_k'] > 80:
            sell_signals += 1
    
    # CCI - Commodity Channel Index
    if 'cci' in indicators:
        if indicators['cci'] < -100:
            buy_signals += 1
        elif indicators['cci'] > 100:
            sell_signals += 1
    
    # ADX - Trend strength (if strong trend, follow the direction)
    if 'adx' in indicators and 'plus_di' in indicators and 'minus_di' in indicators:
        if indicators['adx'] > 25:  # Strong trend
            if indicators['plus_di'] > indicators['minus_di']:
                buy_signals += 1
            elif indicators['minus_di'] > indicators['plus_di']:
                sell_signals += 1
    
    # VWAP - Compare price to VWAP
    if 'vwap' in indicators and 'current_price' in indicators:
        if indicators['current_price'] > indicators['vwap']:
            buy_signals += 1
        elif indicators['current_price'] < indicators['vwap']:
            sell_signals += 1
    
    # Determine final signal
    if buy_signals > sell_signals and buy_signals >= 2:
        return 'BUY'
    elif sell_signals > buy_signals and sell_signals >= 2:
        return 'SELL'
    elif buy_signals == sell_signals:
        return 'NEUTRAL'
    else:
        return 'NEUTRAL'


def calculate_all_indicators(price_data: Dict) -> Dict:
    """
    Calculate all indicators for given price data
    
    Args:
        price_data: Dictionary with 'close', 'high', 'low', 'open', 'volume'
    
    Returns:
        Dictionary with all calculated indicators and signal
    """
    close = price_data.get('close', [])
    high = price_data.get('high', close)
    low = price_data.get('low', close)
    volume = price_data.get('volume', [0] * len(close))
    
    indicators = {}
    
    # Price-based indicators
    indicators['sma_20'] = calculate_sma(close, 20)
    indicators['sma_50'] = calculate_sma(close, 50)
    indicators['ema_12'] = calculate_ema(close, 12)
    indicators['ema_26'] = calculate_ema(close, 26)
    
    # Momentum indicators
    indicators['rsi'] = calculate_rsi(close, 14)
    
    # MACD
    macd = calculate_macd(close)
    indicators['macd'] = macd['macd']
    indicators['macd_signal'] = macd['signal']
    indicators['macd_histogram'] = macd['histogram']
    
    # Bollinger Bands
    bb = calculate_bollinger_bands(close)
    indicators['bb_upper'] = bb['upper']
    indicators['bb_middle'] = bb['middle']
    indicators['bb_lower'] = bb['lower']
    
    # Stochastic
    stoch = calculate_stochastic(high, low, close)
    indicators['stochastic_k'] = stoch['k']
    indicators['stochastic_d'] = stoch['d']
    
    # ATR
    indicators['atr'] = calculate_atr(high, low, close)
    
    # OBV
    indicators['obv'] = calculate_obv(close, volume)
    
    # VWAP - Volume Weighted Average Price
    indicators['vwap'] = calculate_vwap(high, low, close, volume)
    
    # ADX - Average Directional Index
    adx = calculate_adx(high, low, close)
    indicators['adx'] = adx['adx']
    indicators['plus_di'] = adx['plus_di']
    indicators['minus_di'] = adx['minus_di']
    
    # CCI - Commodity Channel Index
    indicators['cci'] = calculate_cci(high, low, close)
    
    # Generate signal
    indicators['signal'] = generate_signal(indicators)
    
    # Current price
    indicators['current_price'] = close[-1] if close else 0.0
    indicators['price_change'] = ((close[-1] - close[0]) / close[0] * 100) if close and len(close) >= 2 and close[0] != 0 else 0.0
    
    return indicators
