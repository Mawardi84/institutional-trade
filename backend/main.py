"""
Trading Signal Monitoring Platform - Backend API
FastAPI server for trading signal analysis
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Optional
from dataclasses import asdict
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from services.indicators import calculate_all_indicators
from services.signal_generator import (
    generate_signal, 
    generate_signals_for_symbols, 
    get_signal_history,
    generate_mock_price_data,
    TradingSignal
)

app = FastAPI(
    title="Trading Signal Monitor API",
    description="API for monitoring and analyzing trading signals",
    version="1.0.0"
)

# CORS configuration - support environment variable for production
cors_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://localhost:5173").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request models
class SymbolRequest(BaseModel):
    symbol: str


class SymbolsRequest(BaseModel):
    symbols: List[str]


class IndicatorRequest(BaseModel):
    close: List[float]
    high: Optional[List[float]] = None
    low: Optional[List[float]] = None
    volume: Optional[List[float]] = None


# Response models
class SignalResponse(BaseModel):
    id: str
    symbol: str
    signal_type: str
    strength: float
    price: float
    target_price: Optional[float]
    stop_loss: Optional[float]
    indicators: Dict[str, float]
    timestamp: str
    status: str


class IndicatorsResponse(BaseModel):
    symbol: str
    indicators: Dict[str, float]
    signal: str


# API Routes

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Trading Signal Monitor API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.post("/api/signals", response_model=List[SignalResponse])
async def get_signals(request: SymbolsRequest):
    """
    Get trading signals for multiple symbols
    
    Args:
        symbols: List of trading symbols
    
    Returns:
        List of trading signals
    """
    try:
        signals = generate_signals_for_symbols(request.symbols)
        return [asdict(signal) for signal in signals]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/signal/{symbol}/history")
async def get_signal_history_endpoint(symbol: str, days: int = 30):
    """
    Get historical signal data for a symbol
    
    Args:
        symbol: Trading symbol
        days: Number of days
    
    Returns:
        Historical signal data
    """
    try:
        history = get_signal_history(symbol, days)
        return history
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/signal/{symbol}/history")
async def get_signal_history_endpoint(symbol: str, days: int = 30):
    """
    Get historical signal data for a symbol
    
    Args:
        symbol: Trading symbol
        days: Number of days
    
    Returns:
        Historical signal data
    """
    try:
        history = get_signal_history(symbol, days)
        return history
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/signal/{symbol}")
async def get_single_signal(symbol: str):
    """
    Get trading signal for a single symbol
    
    Args:
        symbol: Trading symbol
    
    Returns:
        Trading signal
    """
    try:
        price_data = generate_mock_price_data(symbol)
        signal = generate_signal(symbol, price_data)
        return asdict(signal)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/indicators", response_model=Dict)
async def get_indicators(indicator_request: IndicatorRequest, symbol: str = "DEFAULT"):
    """
    Calculate technical indicators for given price data
    
    Args:
        symbol: Trading symbol
        close: List of closing prices
        high: List of high prices
        low: List of low prices
        volume: List of volume values
    
    Returns:
        Calculated indicators
    """
    try:
        price_data = {
            'close': indicator_request.close,
            'high': indicator_request.high or indicator_request.close,
            'low': indicator_request.low or indicator_request.close,
            'volume': indicator_request.volume or [0] * len(indicator_request.close)
        }
        
        indicators = calculate_all_indicators(price_data)
        return {
            "symbol": symbol,
            "indicators": indicators
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/symbols")
async def get_available_symbols():
    """Get list of available trading symbols"""
    return {
        "symbols": [
            {"symbol": "BTCUSD", "name": "Bitcoin/USD", "type": "CRYPTO"},
            {"symbol": "ETHUSD", "name": "Ethereum/USD", "type": "CRYPTO"},
            {"symbol": "AAPL", "name": "Apple Inc.", "type": "STOCK"},
            {"symbol": "GOOGL", "name": "Alphabet Inc.", "type": "STOCK"},
            {"symbol": "TSLA", "name": "Tesla Inc.", "type": "STOCK"},
            {"symbol": "EURUSD", "name": "Euro/USD", "type": "FOREX"},
            {"symbol": "GBPUSD", "name": "British Pound/USD", "type": "FOREX"},
            {"symbol": "USDJPY", "name": "USD/Japanese Yen", "type": "FOREX"},
        ]
    }


@app.get("/api/market/overview")
async def get_market_overview():
    """Get market overview with all signals"""
    try:
        symbols = ["BTCUSD", "ETHUSD", "AAPL", "GOOGL", "TSLA", "EURUSD", "GBPUSD", "USDJPY"]
        signals = generate_signals_for_symbols(symbols)
        
        # Calculate summary
        buy_count = sum(1 for s in signals if s.signal_type == "BUY")
        sell_count = sum(1 for s in signals if s.signal_type == "SELL")
        neutral_count = sum(1 for s in signals if s.signal_type == "NEUTRAL")
        
        return {
            "signals": [asdict(signal) for signal in signals],
            "summary": {
                "total": len(signals),
                "buy": buy_count,
                "sell": sell_count,
                "neutral": neutral_count,
                "market_sentiment": "BULLISH" if buy_count > sell_count else "BEARISH" if sell_count > buy_count else "NEUTRAL"
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
