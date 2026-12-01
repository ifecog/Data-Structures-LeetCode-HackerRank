"""You are given an array prices where prices[i] is the price of a given stock on the ith day.

Find the maximum profit you can achieve. You may complete as many transactions as you like (i.e., buy one and sell one share of the stock multiple times) with the following restrictions:

After you sell your stock, you cannot buy stock on the next day (i.e., cooldown one day).
Note: You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again)."""

def maxProfit(prices: list[int]) -> int:
    if not prices:
        return 0
        
    buy = float("-inf")
    sell = 0
    cooldown = 0
    
    for price in prices:
        prev_sell = sell
        
        # 1. Max profit if we end the day holding a stock
        buy = max(buy, cooldown - price)
        
        # 2. Max profit if we sell a stock today
        sell = max(sell, buy + price)
        
        # 3. Max profit if we are in cooldown today (must follow a sell day)
        cooldown = max(cooldown, prev_sell)
        
    return max(sell, cooldown)


prices = [1,2,3,0,2]
print(maxProfit(prices))