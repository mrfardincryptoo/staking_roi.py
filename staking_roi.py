def calculate_roi(initial_investment, annual_yield_pct):
    # Calculate profit over one year
    profit = initial_investment * (annual_yield_pct / 100)
    return initial_investment + profit

initial = 5000 # ETH/USDT
yield_pct = 8.5
print(f"Total Portfolio after 1 year: {calculate_roi(initial, yield_pct)}")
