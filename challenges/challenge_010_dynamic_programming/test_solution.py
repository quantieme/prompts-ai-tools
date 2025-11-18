import pytest
from solution import CoinChanger


class TestCoinChanger:
    """Test suite for coin change problem."""

    def test_min_coins_basic(self):
        """Test minimum coins for basic case."""
        changer = CoinChanger([1, 5, 10, 25])
        assert changer.min_coins(41) == 4  # 25 + 10 + 5 + 1

    def test_min_coins_exact_match(self):
        """Test when amount exactly matches a coin."""
        changer = CoinChanger([1, 5, 10, 25])
        assert changer.min_coins(25) == 1

    def test_min_coins_zero(self):
        """Test minimum coins for amount 0."""
        changer = CoinChanger([1, 5, 10])
        assert changer.min_coins(0) == 0

    def test_min_coins_impossible(self):
        """Test when amount cannot be made."""
        changer = CoinChanger([5, 10])
        assert changer.min_coins(3) == -1

    def test_min_coins_greedy_fails(self):
        """Test case where greedy algorithm fails."""
        # Greedy would pick 6+6+1=3 coins, but optimal is 4+4+4=3 coins
        changer = CoinChanger([1, 4, 6])
        assert changer.min_coins(12) == 3  # 4+4+4

    def test_coin_combination_basic(self):
        """Test getting one valid combination."""
        changer = CoinChanger([1, 5, 10, 25])
        combo = changer.coin_combination(41)
        assert sum(combo) == 41
        assert len(combo) == 4

    def test_coin_combination_impossible(self):
        """Test combination when impossible."""
        changer = CoinChanger([5, 10])
        assert changer.coin_combination(3) == []

    def test_coin_combination_zero(self):
        """Test combination for amount 0."""
        changer = CoinChanger([1, 5, 10])
        assert changer.coin_combination(0) == []

    def test_count_ways_basic(self):
        """Test counting ways for basic case."""
        changer = CoinChanger([1, 5, 10])
        # Ways to make 10: [10], [5,5], [5,1,1,1,1,1], [1,1,1,1,1,1,1,1,1,1]
        assert changer.count_ways(10) == 4

    def test_count_ways_zero(self):
        """Test counting ways for amount 0."""
        changer = CoinChanger([1, 5, 10])
        assert changer.count_ways(0) == 1  # Empty set

    def test_count_ways_single_coin(self):
        """Test counting with only one coin type."""
        changer = CoinChanger([5])
        assert changer.count_ways(10) == 1  # Only [5,5]
        assert changer.count_ways(7) == 0  # Impossible

    def test_can_make_amount_true(self):
        """Test checking if amount can be made."""
        changer = CoinChanger([1, 5, 10, 25])
        assert changer.can_make_amount(37) is True

    def test_can_make_amount_false(self):
        """Test checking impossible amount."""
        changer = CoinChanger([5, 10])
        assert changer.can_make_amount(3) is False

    def test_can_make_amount_zero(self):
        """Test checking amount 0."""
        changer = CoinChanger([5, 10])
        assert changer.can_make_amount(0) is True

    def test_duplicate_coins(self):
        """Test that duplicate coins are handled correctly."""
        changer = CoinChanger([1, 5, 5, 10, 10])
        assert changer.min_coins(15) == 2  # 10 + 5

    def test_large_amount(self):
        """Test with large amount."""
        changer = CoinChanger([1, 5, 10, 25])
        assert changer.min_coins(100) == 4  # 25*4
        assert changer.can_make_amount(100) is True

    def test_unusual_denominations(self):
        """Test with unusual coin denominations."""
        changer = CoinChanger([3, 7])
        assert changer.min_coins(11) == -1  # Impossible
        assert changer.min_coins(10) == 2  # 3 + 7
        assert changer.min_coins(21) == 3  # 7 + 7 + 7

    def test_count_ways_complex(self):
        """Test counting ways with complex scenario."""
        changer = CoinChanger([1, 2, 5])
        # Many ways to make 5
        ways = changer.count_ways(5)
        assert ways == 4  # [5], [2,2,1], [2,1,1,1], [1,1,1,1,1]
