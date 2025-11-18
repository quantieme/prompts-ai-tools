from typing import List


class CoinChanger:
    def __init__(self, coins: List[int]):
        """Initialize with available coin denominations."""
        # Remove duplicates and sort
        self.coins = sorted(set(coins))

    def min_coins(self, amount: int) -> int:
        """Find minimum number of coins to make amount using DP."""
        if amount == 0:
            return 0

        # dp[i] = minimum coins to make amount i
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for coin in self.coins:
                if coin <= i:
                    dp[i] = min(dp[i], dp[i - coin] + 1)

        return dp[amount] if dp[amount] != float('inf') else -1

    def coin_combination(self, amount: int) -> List[int]:
        """Return ONE valid combination that uses minimum coins."""
        if amount == 0:
            return []

        # First compute min coins needed
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for coin in self.coins:
                if coin <= i:
                    dp[i] = min(dp[i], dp[i - coin] + 1)

        if dp[amount] == float('inf'):
            return []

        # Backtrack to find one combination
        result = []
        current = amount

        while current > 0:
            for coin in self.coins:
                if coin <= current and dp[current - coin] == dp[current] - 1:
                    result.append(coin)
                    current -= coin
                    break

        return sorted(result, reverse=True)

    def count_ways(self, amount: int) -> int:
        """Count total number of ways to make amount."""
        if amount == 0:
            return 1

        # dp[i] = number of ways to make amount i
        dp = [0] * (amount + 1)
        dp[0] = 1

        # For each coin, update all amounts
        for coin in self.coins:
            for i in range(coin, amount + 1):
                dp[i] += dp[i - coin]

        return dp[amount]

    def can_make_amount(self, amount: int) -> bool:
        """Check if amount can be made with available coins."""
        if amount == 0:
            return True

        dp = [False] * (amount + 1)
        dp[0] = True

        for i in range(1, amount + 1):
            for coin in self.coins:
                if coin <= i and dp[i - coin]:
                    dp[i] = True
                    break

        return dp[amount]
