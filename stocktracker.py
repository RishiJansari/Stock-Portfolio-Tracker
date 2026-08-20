"""Stock Portfolio Tracker"""
 
# Hardcoded dictionary of stock prices (price per share, in $)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 145,
    "MSFT": 330,
    "META": 300,
    "NFLX": 420
}
 
 
def show_available_stocks():
    """Display the list of stocks and their prices."""
    print("\nAvailable Stocks and Prices ($ per share):")
    print("-" * 40)
    for stock, price in stock_prices.items():
        print(f"{stock:<10} ${price}")
    print("-" * 40)
 
 
def get_portfolio_from_user():
    """
    Take stock names and quantities from the user.
    Returns a dictionary: {stock_name: quantity}
    """
    portfolio = {}
    print("\nEnter your stock holdings (type 'done' when finished).")
 
    while True:
        stock_name = input("\nEnter stock symbol (e.g., AAPL): ").upper().strip()
 
        if stock_name == "DONE":
            break
 
        if stock_name not in stock_prices:
            print(f"'{stock_name}' not found in price list. Please choose from the list above.")
            continue
 
        try:
            quantity = int(input(f"Enter quantity of {stock_name} you own: "))
            if quantity < 0:
                print("Quantity cannot be negative. Try again.")
                continue
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
 
        # If the stock is entered again, add to the existing quantity
        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
 
    return portfolio
 
 
def calculate_investment(portfolio):
    """
    Calculate total investment value and per-stock breakdown.
    Returns (breakdown_list, total_value)
    """
    breakdown = []
    total_value = 0
 
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        value = price * qty
        total_value += value
        breakdown.append((stock, qty, price, value))
 
    return breakdown, total_value
 
 
def display_summary(breakdown, total_value):
    """Print a formatted summary of the portfolio."""
    print("\n" + "=" * 50)
    print("PORTFOLIO SUMMARY")
    print("=" * 50)
    print(f"{'Stock':<10}{'Qty':<8}{'Price($)':<12}{'Value($)':<10}")
    print("-" * 50)
 
    for stock, qty, price, value in breakdown:
        print(f"{stock:<10}{qty:<8}{price:<12}{value:<10}")
 
    print("-" * 50)
    print(f"TOTAL INVESTMENT VALUE: ${total_value}")
    print("=" * 50)
 
 
def save_to_file(breakdown, total_value):
    """Optionally save the portfolio summary to a .txt or .csv file."""
    choice = input("\nDo you want to save this summary to a file? (yes/no): ").lower().strip()
 
    if choice not in ("yes", "y"):
        print("Skipping file save.")
        return
 
    file_format = input("Choose file format - txt or csv: ").lower().strip()
 
    if file_format == "csv":
        filename = "portfolio_summary.csv"
        with open(filename, "w") as f:
            f.write("Stock,Quantity,Price($),Value($)\n")
            for stock, qty, price, value in breakdown:
                f.write(f"{stock},{qty},{price},{value}\n")
            f.write(f"Total,,,{total_value}\n")
 
    else:
        filename = "portfolio_summary.txt"
        with open(filename, "w") as f:
            f.write("PORTFOLIO SUMMARY\n")
            f.write("=" * 40 + "\n")
            f.write(f"{'Stock':<10}{'Qty':<8}{'Price($)':<12}{'Value($)':<10}\n")
            f.write("-" * 40 + "\n")
            for stock, qty, price, value in breakdown:
                f.write(f"{stock:<10}{qty:<8}{price:<12}{value:<10}\n")
            f.write("-" * 40 + "\n")
            f.write(f"TOTAL INVESTMENT VALUE: ${total_value}\n")
 
    print(f"Summary saved successfully as '{filename}'.")
 
 
def main():
    print("Welcome to the Stock Portfolio Tracker!")
    show_available_stocks()
 
    portfolio = get_portfolio_from_user()
 
    if not portfolio:
        print("\nNo stocks entered. Exiting program.")
        return
 
    breakdown, total_value = calculate_investment(portfolio)
    display_summary(breakdown, total_value)
    save_to_file(breakdown, total_value)
 
    print("\nThank you for using the Stock Portfolio Tracker!")
 
 
if __name__ == "__main__":
    main()