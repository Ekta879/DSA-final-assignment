def max_profit(max_trades, daily_prices):
    n = len(daily_prices)
    
    if n == 0 or max_trades == 0:
        return 0

    # DP table
    dp = [[0] * n for _ in range(max_trades + 1)]

    for t in range(1, max_trades + 1):
        best_buy = -daily_prices[0]
        for i in range(1, n):
            dp[t][i] = max(dp[t][i - 1], daily_prices[i] + best_buy)
            best_buy = max(best_buy, dp[t - 1][i] - daily_prices[i])

    return dp[max_trades][n - 1]


# Test the function
if __name__ == "__main__":
    max_trades = 2
    daily_prices = [2000, 4000, 1000]

    print("Maximum Profit:", max_profit(max_trades, daily_prices))
