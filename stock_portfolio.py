"""
Stock Portfolio Tracker
------------------------
Task 2: Stock Portfolio Tracker

Goal: A simple console-based tracker that calculates total investment
value based on manually defined (hardcoded) stock prices.

Scope:
    - User inputs stock names and quantities.
    - Stock prices come from a hardcoded dictionary.
    - Displays total investment value.
    - Optionally saves the result to a .txt or .csv file.

Key Concepts Used: dictionary, input/output, basic arithmetic, file handling.
"""

import csv
from datetime import datetime

# ---------------------------------------------------------
# 1. Hardcoded stock prices (dictionary)
#    Feel free to add more stocks or change prices here.
# ---------------------------------------------------------
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 145,
    "MSFT": 410,
    "META": 480,
    "NFLX": 620,
}


def show_available_stocks():
    """Print the list of stocks and their hardcoded prices."""
    print("\n📈 Available Stocks:")
    print("-" * 30)
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<8} ₹{price}")
    print("-" * 30)


def get_portfolio_input():
    """
    Repeatedly ask the user for a stock symbol and quantity.
    Returns a list of dictionaries like:
        [{"symbol": "AAPL", "quantity": 10, "price": 180, "value": 1800}, ...]
    """
    portfolio = []

    print("\nEnter stock symbol and quantity one at a time.")
    print("Type 'done' as the stock symbol when you're finished.\n")

    while True:
        symbol = input("Enter stock symbol (or 'done' to finish): ").upper().strip()

        if symbol == "DONE":
            break

        # Validate the stock symbol exists in our hardcoded dictionary
        if symbol not in STOCK_PRICES:
            print(f"❌ '{symbol}' is not in our price list. Try one of the stocks shown above.")
            continue

        # Validate the quantity is a positive whole number
        quantity_input = input(f"Enter quantity for {symbol}: ").strip()
        if not quantity_input.isdigit() or int(quantity_input) <= 0:
            print("❌ Please enter a valid positive whole number for quantity.")
            continue

        quantity = int(quantity_input)
        price = STOCK_PRICES[symbol]
        value = price * quantity

        portfolio.append({
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "value": value,
        })

        print(f"✅ Added: {quantity} share(s) of {symbol} @ ₹{price} = ₹{value}\n")

    return portfolio


def display_summary(portfolio):
    """Print a formatted summary table and the total investment value."""
    if not portfolio:
        print("\nNo stocks were entered. Nothing to summarize.")
        return 0

    print("\n" + "=" * 50)
    print("PORTFOLIO SUMMARY".center(50))
    print("=" * 50)
    print(f"{'Symbol':<10}{'Quantity':<12}{'Price':<12}{'Value':<12}")
    print("-" * 50)

    total_investment = 0
    for entry in portfolio:
        print(f"{entry['symbol']:<10}{entry['quantity']:<12}₹{entry['price']:<11}₹{entry['value']:<11}")
        total_investment += entry["value"]

    print("-" * 50)
    print(f"💰 TOTAL INVESTMENT VALUE: ₹{total_investment}")
    print("=" * 50)

    return total_investment


def save_to_txt(portfolio, total_investment, filename="portfolio_report.txt"):
    """Save the portfolio summary to a plain text file."""
    with open(filename, "w", encoding="utf-8") as file:
        file.write("STOCK PORTFOLIO REPORT\n")
        file.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write("=" * 50 + "\n")
        file.write(f"{'Symbol':<10}{'Quantity':<12}{'Price':<12}{'Value':<12}\n")
        file.write("-" * 50 + "\n")

        for entry in portfolio:
            file.write(
                f"{entry['symbol']:<10}{entry['quantity']:<12}"
                f"{entry['price']:<12}{entry['value']:<12}\n"
            )

        file.write("-" * 50 + "\n")
        file.write(f"TOTAL INVESTMENT VALUE: {total_investment}\n")

    print(f"📄 Report saved to '{filename}'")


def save_to_csv(portfolio, total_investment, filename="portfolio_report.csv"):
    """Save the portfolio summary to a CSV file."""
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Symbol", "Quantity", "Price", "Value"])

        for entry in portfolio:
            writer.writerow([entry["symbol"], entry["quantity"], entry["price"], entry["value"]])

        writer.writerow([])
        writer.writerow(["Total Investment Value", "", "", total_investment])

    print(f"📄 Report saved to '{filename}'")


def ask_to_save(portfolio, total_investment):
    """Ask the user whether (and how) to save the report to a file."""
    choice = input(
        "\nSave this report to a file? (txt / csv / n): "
    ).lower().strip()

    while choice not in ("txt", "csv", "n"):
        choice = input("Please enter 'txt', 'csv', or 'n': ").lower().strip()

    if choice == "txt":
        save_to_txt(portfolio, total_investment)
    elif choice == "csv":
        save_to_csv(portfolio, total_investment)
    else:
        print("Skipped saving to file.")


def main():
    print("=" * 50)
    print("📊  WELCOME TO THE STOCK PORTFOLIO TRACKER  📊".center(50))
    print("=" * 50)

    show_available_stocks()
    portfolio = get_portfolio_input()
    total_investment = display_summary(portfolio)

    if portfolio:
        ask_to_save(portfolio, total_investment)

    print("\nThanks for using the Stock Portfolio Tracker! 👋")


if __name__ == "__main__":
    main()
