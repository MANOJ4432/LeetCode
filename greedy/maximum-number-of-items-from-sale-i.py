
        
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:

        n = len(items)

        # Find cheapest item
        min_price = min(price for factor, price in items)

        # Calculate reward for first purchase
        rewards = []

        for i in range(n):
            factor, price = items[i]

            free = 0

            for j in range(n):
                if i != j and items[j][0] % factor == 0:
                    free += 1

            rewards.append((price, free + 1))

        # 0/1 Knapsack
        INF = float('-inf')

        dp = [INF] * (budget + 1)
        dp[0] = 0

        for price, reward in rewards:

            for c in range(budget, price - 1, -1):

                dp[c] = max(
                    dp[c],
                    dp[c - price] + reward
                )

        # Buy cheapest items using remaining budget
        ans = 0

        for c in range(budget + 1):

            if dp[c] != INF:
                total = dp[c] + (budget - c) // min_price
                ans = max(ans, total)

        return ans
