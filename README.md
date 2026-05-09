# Binance Futures Testnet Trading Bot

A production-ready Python CLI trading bot for Binance Futures Testnet (USDT-M), built with clean coding practices, robust exception handling, and structured logging.

---

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Comprehensive input validation
- Custom exception handling (API, Network, Config, Validation)
- Structured logging to a centralized file
- Enhanced CLI UX with colored output and formatted tables using `rich`
- Fully typed using Python type hints
- Clean architectural separation of logic (CLI layer vs API client)

---

## Project Structure

```txt
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance API wrapper
│   ├── orders.py          # Order placement logic
│   ├── models.py          # Data models and validation
│   ├── logging_config.py  # Logging configuration
│   └── exceptions.py      # Custom exception classes
│
├── data/
│   └── historical_data.csv # Historical dataset
│
├── analysis/
│   └── analyze_data.py    # Analytics scripts
│
├── logs/                  # Centralized log storage
│   └── trading_bot.log
│
├── cli.py                 # Command Line Interface entry point
├── .env.example           # Environment variables template
├── requirements.txt       # Project dependencies
└── README.md              # Project documentation
```

---

## Setup Instructions

### 1. Clone Repository

```bash
git clone <your_repo_link>
cd trading_bot
```

### 2. Set Up Virtual Environment

It is highly recommended to use a virtual environment:

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configuration

Copy the example environment file and update it with your Binance Futures Testnet credentials:

```bash
cp .env.example .env
```

Edit the `.env` file:
```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

*Note: You can generate testnet API keys from [Binance Futures Testnet](https://testnet.binancefuture.com).*

---

## Usage Examples

Run the bot from the command line using `cli.py`.

### 1. Place a MARKET BUY Order

For MARKET orders, `price` is omitted safely.

```bash
python cli.py place-order \
  --symbol BTCUSDT \
  --side BUY \
  --type MARKET \
  --quantity 0.001
```

### 2. Place a LIMIT SELL Order

For LIMIT orders, `price` is required.

```bash
python cli.py place-order \
  --symbol BTCUSDT \
  --side SELL \
  --type LIMIT \
  --quantity 0.001 \
  --price 95000
```

---

## Logging

All execution logs, including API requests, responses, network errors, and validation warnings, are centrally saved to prevent console noise.

**Log File Location:**
```txt
logs/trading_bot.log
```

### Sample Log Output

```txt
2026-05-09 12:10:01,112 - trading_bot - INFO - Sending MARKET order request | Symbol=BTCUSDT Side=BUY Qty=0.001
2026-05-09 12:10:02,891 - trading_bot - INFO - MARKET order successful | Response: {'orderId': 123456789, 'status': 'FILLED', ...}
2026-05-09 12:20:01,112 - trading_bot - INFO - Sending LIMIT order request | Symbol=BTCUSDT Side=SELL Qty=0.001 Price=95000
2026-05-09 12:20:02,891 - trading_bot - INFO - LIMIT order successful | Response: {'orderId': 987654321, 'status': 'NEW', ...}
```

---

## Dataset Analysis

The project also includes a historical trading dataset for basic analytics.
Run:
```bash
python analysis/analyze_data.py
```

Features:
* order statistics
* average execution price
* fee analysis
* PnL analysis
* BUY/SELL distribution

---
# Why This Helps
This makes your submission look like:
✅ trading bot  
✅ data handling  
✅ analytics  
✅ Python ecosystem knowledge  
✅ scalable structure  

---
# Optional Extra Upgrade
Future Improvements:
- strategy backtesting
- signal generation
- ML-based prediction
- automated trade execution

---

## Assumptions & Design Choices

1. **Target Environment:** Strictly designed for Binance USDT-M Futures Testnet.
2. **Pricing Mechanism:** Market orders ignore prices to adhere to standard market practices safely.
3. **Log Segregation:** By design, the console is meant strictly for clean, human-readable feedback (using `rich` tables), while all underlying details (network errors, JSON responses) are logged to the file to avoid overwhelming the CLI user.
4. **Validations:** A quantity of `0` or negative values will throw immediate validation errors.
