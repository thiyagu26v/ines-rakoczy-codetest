# AAPL Historical Price Tracker

Fetches Apple Inc. (AAPL) historical closing prices and generates a line chart visualization.

## Setup

```bash
python -m venv venv
source venv/bin/activate       # Linux/Mac
venv\Scripts\activate           # Windows
pip install -r requirements.txt
```

## Usage

### 1. Fetch price data

```bash
python fetch_prices.py
```

Downloads AAPL closing prices (Feb 2025 – Feb 2026) and saves them to `historicalPrices.json`.

### 2. Generate chart

```bash
python chart.py
```

Reads `historicalPrices.json` and creates a line chart saved as `chart.png`.

## Output

- `historicalPrices.json` — JSON array of daily closing prices
- `chart.png` — Line chart of AAPL price history

## Sample Chart

![AAPL Historical Prices](chart.png)
