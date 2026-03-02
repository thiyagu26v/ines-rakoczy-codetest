import json
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime


def load_prices(filename):
    """Load historical price data from a JSON file."""
    with open(filename, "r") as f:
        return json.load(f)


def create_chart(prices, output_file,ticker):
    """Generate a line chart from historical price data."""
    dates = [datetime.strptime(entry["Date"], "%Y-%m-%d") for entry in prices]
    closes = [entry["Close"] for entry in prices]

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(dates, closes, color="#1a73e8", linewidth=1.5)

    ax.set_title("Apple (AAPL) \u2013 Historical close prices (last year)",
                 fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Date", fontsize=12)
    ax.set_ylabel("Close (USD)", fontsize=12)

    ax.xaxis.set_major_locator(mdates.MonthLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    plt.xticks(rotation=45, ha="right")

    ax.grid(True, linestyle="--", alpha=0.5)
    ax.set_xlim(dates[0], dates[-1])

    plt.tight_layout()
    plt.savefig(output_file, dpi=150)
    print(f"Chart saved to {output_file}")


def main():
    ticker = "AAPL"
    input_file = "historicalPrices.json"
    output_file = "chart.png"

    try:
        prices = load_prices(input_file)
    except FileNotFoundError:
        print(f"Error: {input_file} not found. Run fetch_prices.py first.")
        return

    print(f"Loaded {len(prices)} records from {input_file}")
    create_chart(prices, output_file, ticker)


if __name__ == "__main__":
    main()
