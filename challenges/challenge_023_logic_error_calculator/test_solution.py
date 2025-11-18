import pytest
from solution import ScientificCalculator


class TestScientificCalculator:
    """Test suite for logic error fixes in calculator."""

    def test_factorial_basic(self):
        """Test basic factorial calculations."""
        calc = ScientificCalculator()

        assert calc.factorial(0) == 1
        assert calc.factorial(1) == 1
        assert calc.factorial(5) == 120
        assert calc.factorial(10) == 3628800

    def test_factorial_edge_cases(self):
        """Test factorial edge cases."""
        calc = ScientificCalculator()

        assert calc.factorial(2) == 2
        assert calc.factorial(3) == 6
        assert calc.factorial(4) == 24

    def test_is_prime_basic(self):
        """Test prime number identification."""
        calc = ScientificCalculator()

        assert calc.is_prime(2) is True
        assert calc.is_prime(3) is True
        assert calc.is_prime(5) is True
        assert calc.is_prime(7) is True
        assert calc.is_prime(11) is True

    def test_is_prime_non_primes(self):
        """Test non-prime identification."""
        calc = ScientificCalculator()

        assert calc.is_prime(0) is False
        assert calc.is_prime(1) is False
        assert calc.is_prime(4) is False
        assert calc.is_prime(6) is False
        assert calc.is_prime(8) is False
        assert calc.is_prime(9) is False

    def test_is_prime_large(self):
        """Test prime checking with larger numbers."""
        calc = ScientificCalculator()

        assert calc.is_prime(97) is True
        assert calc.is_prime(100) is False
        assert calc.is_prime(101) is True

    def test_gcd_basic(self):
        """Test GCD calculation."""
        calc = ScientificCalculator()

        assert calc.gcd(48, 18) == 6
        assert calc.gcd(12, 8) == 4
        assert calc.gcd(100, 50) == 50
        assert calc.gcd(7, 13) == 1  # Coprime

    def test_gcd_edge_cases(self):
        """Test GCD edge cases."""
        calc = ScientificCalculator()

        assert calc.gcd(0, 5) == 5
        assert calc.gcd(5, 0) == 5
        assert calc.gcd(1, 1) == 1
        assert calc.gcd(17, 17) == 17

    def test_gcd_order_independence(self):
        """Test that GCD(a, b) == GCD(b, a)."""
        calc = ScientificCalculator()

        assert calc.gcd(48, 18) == calc.gcd(18, 48)
        assert calc.gcd(100, 35) == calc.gcd(35, 100)

    def test_power_positive_exponent(self):
        """Test power with positive exponents."""
        calc = ScientificCalculator()

        assert calc.power(2, 3) == 8
        assert calc.power(5, 2) == 25
        assert calc.power(10, 3) == 1000

    def test_power_zero_exponent(self):
        """Test power with zero exponent."""
        calc = ScientificCalculator()

        assert calc.power(2, 0) == 1
        assert calc.power(100, 0) == 1
        assert calc.power(0.5, 0) == 1

    def test_power_negative_exponent(self):
        """Test power with negative exponents."""
        calc = ScientificCalculator()

        assert calc.power(2, -1) == 0.5
        assert calc.power(2, -2) == 0.25
        assert calc.power(10, -1) == 0.1
        assert abs(calc.power(5, -2) - 0.04) < 0.0001

    def test_power_fractional_base(self):
        """Test power with fractional base."""
        calc = ScientificCalculator()

        assert abs(calc.power(0.5, 2) - 0.25) < 0.0001
        assert abs(calc.power(0.1, 3) - 0.001) < 0.0001

    def test_fibonacci_basic(self):
        """Test Fibonacci sequence."""
        calc = ScientificCalculator()

        assert calc.fibonacci(0) == 0
        assert calc.fibonacci(1) == 1
        assert calc.fibonacci(2) == 1
        assert calc.fibonacci(3) == 2
        assert calc.fibonacci(4) == 3
        assert calc.fibonacci(5) == 5
        assert calc.fibonacci(6) == 8
        assert calc.fibonacci(7) == 13

    def test_fibonacci_larger(self):
        """Test Fibonacci with larger indices."""
        calc = ScientificCalculator()

        assert calc.fibonacci(10) == 55
        assert calc.fibonacci(15) == 610
        assert calc.fibonacci(20) == 6765

    def test_lcm(self):
        """Test least common multiple."""
        calc = ScientificCalculator()

        assert calc.lcm(4, 6) == 12
        assert calc.lcm(12, 18) == 36
        assert calc.lcm(7, 5) == 35  # Coprime

    def test_lcm_edge_cases(self):
        """Test LCM edge cases."""
        calc = ScientificCalculator()

        assert calc.lcm(0, 5) == 0
        assert calc.lcm(1, 10) == 10
        assert calc.lcm(5, 5) == 5

    def test_is_perfect_square(self):
        """Test perfect square detection."""
        calc = ScientificCalculator()

        assert calc.is_perfect_square(0) is True
        assert calc.is_perfect_square(1) is True
        assert calc.is_perfect_square(4) is True
        assert calc.is_perfect_square(9) is True
        assert calc.is_perfect_square(16) is True
        assert calc.is_perfect_square(25) is True

    def test_is_not_perfect_square(self):
        """Test non-perfect squares."""
        calc = ScientificCalculator()

        assert calc.is_perfect_square(2) is False
        assert calc.is_perfect_square(3) is False
        assert calc.is_perfect_square(5) is False
        assert calc.is_perfect_square(10) is False

    def test_sum_of_divisors(self):
        """Test sum of divisors."""
        calc = ScientificCalculator()

        assert calc.sum_of_divisors(6) == 12  # 1+2+3+6
        assert calc.sum_of_divisors(12) == 28  # 1+2+3+4+6+12
        assert calc.sum_of_divisors(1) == 1

    def test_sum_of_divisors_prime(self):
        """Test sum of divisors for prime numbers."""
        calc = ScientificCalculator()

        # For prime p, divisors are 1 and p
        assert calc.sum_of_divisors(7) == 8  # 1+7
        assert calc.sum_of_divisors(11) == 12  # 1+11

    def test_complex_calculations(self):
        """Test combination of multiple operations."""
        calc = ScientificCalculator()

        # GCD and LCM relationship: gcd(a,b) * lcm(a,b) = a * b
        a, b = 12, 18
        assert calc.gcd(a, b) * calc.lcm(a, b) == a * b

        # Power and factorial
        assert calc.power(2, calc.factorial(3)) == 64  # 2^6 = 64

        # Fibonacci properties
        # F(n) is even if and only if n is divisible by 3
        assert calc.fibonacci(6) % 2 == 0  # F(6) = 8
        assert calc.fibonacci(7) % 2 == 1  # F(7) = 13
