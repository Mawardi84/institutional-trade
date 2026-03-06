# Trading Signal Monitoring Platform

A real-time trading signal monitoring platform built with Python (backend) and React.js (frontend). The platform calculates technical indicators using mathematical formulas and generates trading signals.

## Project Structure

```
institutional-trade/
├── backend/
│   ├── main.py                 # FastAPI server
│   ├── requirements.txt        # Python dependencies
│   └── services/
│       ├── __init__.py
│       ├── indicators.py       # Technical indicators math logic
│       └── signal_generator.py # Signal generation logic
└── frontend/
    ├── package.json            # Node.js dependencies
    ├── vite.config.js          # Vite configuration
    ├── index.html              # HTML entry point
    └── src/
        ├── main.jsx            # React entry point
        ├── App.jsx             # Main App component
        ├── App.css             # Global styles
        ├── services/
        │   └── api.js          # API service
        ├── pages/
        │   ├── Dashboard.jsx   # Dashboard page
        │   └── SignalDetail.jsx # Signal detail page
        └── components/
            └── SignalCard.jsx # Signal card component
```

## Features

### Backend (Python)
- **Technical Indicators**: SMA, EMA, RSI, MACD, Bollinger Bands, Stochastic, ATR, OBV
- **Signal Generation**: Automatic BUY/SELL/NEUTRAL signals based on indicator analysis
- **REST API**: FastAPI endpoints for signals, indicators, and market overview

### Frontend (React.js)
- **Dashboard**: Real-time overview of all trading signals
- **Signal Cards**: Visual display of signal strength, price, and targets
- **Detail View**: Comprehensive indicator analysis with charts
- **Responsive Design**: Modern dark theme with gradient backgrounds

## Installation & Running

### Backend

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment (optional but recommended):
```bash
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the server:
```bash
python main.py
```

The backend will run at `http://localhost:8000`

### Frontend

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

The frontend will run at `http://localhost:5173`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Root endpoint |
| GET | `/health` | Health check |
| GET | `/api/symbols` | Available trading symbols |
| POST | `/api/signals` | Get signals for multiple symbols |
| GET | `/api/signal/{symbol}` | Get signal for a single symbol |
| GET | `/api/signal/{symbol}/history` | Get historical signal data |
| POST | `/api/indicators` | Calculate technical indicators |
| GET | `/api/market/overview` | Market overview with all signals |

## Technical Indicators Implemented

| Indicator | Description |
|-----------|-------------|
| **SMA** | Simple Moving Average |
| **EMA** | Exponential Moving Average |
| **RSI** | Relative Strength Index (14-period) |
| **MACD** | Moving Average Convergence Divergence |
| **Bollinger Bands** | Upper, Middle, Lower bands |
| **Stochastic** | %K and %D oscillators |
| **ATR** | Average True Range |
| **OBV** | On-Balance Volume |
| **VWAP** | Volume Weighted Average Price |
| **ADX** | Average Directional Index (+DI, -DI) |
| **CCI** | Commodity Channel Index |

## Signal Logic

The signal is generated based on consensus from multiple indicators:
- **RSI**: < 30 (BUY), > 70 (SELL)
- **MACD**: MACD above signal line (BUY), below (SELL)
- **Stochastic**: < 20 (BUY), > 80 (SELL)
- **Bollinger Bands**: Price near lower band (BUY), near upper band (SELL)
- **CCI**: < -100 (BUY), > 100 (SELL)
- **ADX**: > 25 with +DI > -DI (BUY), > 25 with -DI > +DI (SELL)
- **VWAP**: Price above VWAP (BUY), below VWAP (SELL)

## Technology Stack

- **Backend**: Python, FastAPI, NumPy, Pandas
- **Frontend**: React.js, Vite, Recharts, Lucide React
- **Styling**: CSS3 with custom dark theme
