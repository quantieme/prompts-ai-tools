# Challenge 10: Dynamic Programming - Coin Change Problem

**Difficulty**: Medium
**Category**: Algorithms
**Estimated Time**: 25 minutes

## Problem

Given a set of coin denominations and a target amount, find:
1. The minimum number of coins needed to make that amount
2. All possible combinations of coins that sum to the amount

## Requirements

Implement a `CoinChanger` class with the following methods:

```python
class CoinChanger:
    def __init__(self, coins: List[int]):
        """
        Initialize with available coin denominations.

        Args:
            coins: List of coin values (positive integers)
        """
        pass

    def min_coins(self, amount: int) -> int:
        """
        Find minimum number of coins to make amount.

        Args:
            amount: Target amount (non-negative integer)

        Returns:
            Minimum number of coins needed, or -1 if impossible
        """
        pass

    def coin_combination(self, amount: int) -> List[int]:
        """
        Return ONE valid combination that uses minimum coins.

        Args:
            amount: Target amount

        Returns:
            List of coin values that sum to amount (using min coins)
            Empty list if impossible
        """
        pass

    def count_ways(self, amount: int) -> int:
        """
        Count total number of ways to make amount.

        Order doesn't matter: [1,2] and [2,1] count as same way.

        Args:
            amount: Target amount

        Returns:
            Number of distinct combinations
        """
        pass

    def can_make_amount(self, amount: int) -> bool:
        """
        Check if amount can be made with available coins.

        Args:
            amount: Target amount

        Returns:
            True if amount can be made
        """
        pass
```

## Example

```python
changer = CoinChanger([1, 5, 10, 25])

# Minimum coins for 41 cents
min_coins = changer.min_coins(41)  # Returns: 4 (25 + 10 + 5 + 1)

# Get one combination
combo = changer.coin_combination(41)  # Returns: [25, 10, 5, 1]

# Count all ways to make 10 cents
ways = changer.count_ways(10)  # Returns: 4
# Ways: [10], [5,5], [5,1,1,1,1,1], [1,1,1,1,1,1,1,1,1,1]

# Check if possible
possible = changer.can_make_amount(3)  # Returns: True (1+1+1)
```

## Constraints

- 1 ≤ len(coins) ≤ 12
- 1 ≤ coin value ≤ 100
- 0 ≤ amount ≤ 10,000
- Coins array may have duplicates (treat as one denomination)
- Unlimited supply of each coin denomination

## Evaluation Criteria

1. **Correctness**: Correct answers for all methods
2. **Efficiency**: Use dynamic programming, not brute force
3. **Edge Cases**: Handle amount=0, impossible amounts, large amounts
4. **Code Quality**: Clean DP implementation with proper memoization
