# Binance Futures Testnet Trading Bot

A simple Python CLI trading bot for Binance Futures Testnet (USDT-M).

---

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Input validation
- Logging support
- Structured project architecture
- Exception handling
- Binance Futures Testnet integration

---

## Tech Stack

- Python 3
- python-binance
- argparse
- rich
- logging

---

## Setup Instructions

### 1. Clone Repository

```bash
git clone <your_repo_link>
cd trading_bot
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Create .env File

Copy `.env.example` and create `.env`

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

---

## Binance Futures Testnet

Register at:

[https://testnet.binancefuture.com](https://testnet.binancefuture.com)

Generate your API keys from the dashboard.

---

# Usage

## MARKET BUY Order

```bash
python cli.py \
--symbol BTCUSDT \
--side BUY \
--type MARKET \
--quantity 0.001
```

---

## LIMIT SELL Order

```bash
python cli.py \
--symbol BTCUSDT \
--side SELL \
--type LIMIT \
--quantity 0.001 \
--price 95000
```

---

## Logs

Logs are stored inside:

```txt
logs/
```

Includes:

* API requests
* API responses
* errors
* validation failures

---

## Assumptions

* Uses Binance USDT-M Futures Testnet
* User already has API credentials
* Internet connection is available

---

## Sample Output

```txt
Order placed successfully.
Order ID: 123456789
Status: FILLED
```
