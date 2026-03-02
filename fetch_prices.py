import yfinance as yf
import json


def fetch_historical_prices(ticker, start_date, end_date):
    """Fetch historical closing prices for a given stock ticker."""
    stock = yf.Ticker(ticker)
    data = stock.history(start=start_date, end=end_date)

    if data.empty:
        print(f"No data found for {ticker} between {start_date} and {end_date}")
        return []

    prices = []
    for date, row in data.iterrows():
        prices.append({
            "Date": date.strftime("%Y-%m-%d"),
            "Close": round(row["Close"], 10)
        })

    return prices


def save_to_json(data, filename):
    """Save data to a JSON file."""
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)


def main():
    ticker = "AAPL"
    start_date = "2025-02-10"
    end_date = "2026-02-10"
    output_file = "historicalPrices.json"

    print(f"Fetching {ticker} closing prices from {start_date} to {end_date}...")

    try:
        prices = fetch_historical_prices(ticker, start_date, end_date)
    except Exception as e:
        print(f"Error fetching data: {e}")
        return

    if prices:
        save_to_json(prices, output_file)
        print(f"Saved {len(prices)} records to {output_file}")
        print(f"Date range: {prices[0]['Date']} to {prices[-1]['Date']}")
    else:
        print("No data was fetched. Please check your internet connection and try again.")


if __name__ == "__main__":
    main()
