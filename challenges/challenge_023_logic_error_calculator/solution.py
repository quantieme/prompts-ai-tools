import math


class ScientificCalculator:
    def factorial(self, n: int) -> int:
        """Calculate factorial of n."""
        # FIX: 0! = 1, and range should include n
        if n < 0:
            raise ValueError("Factorial not defined for negative numbers")
        if n == 0 or n == 1:
            return 1

        result = 1
        for i in range(2, n + 1):  # FIX: Include n
            result *= i
        return result

    def is_prime(self, n: int) -> bool:
        """Check if n is prime."""
        # FIX: Correct logic for prime checking
        if n < 2:
            return False  # FIX: Numbers < 2 are not prime

        # Check divisibility up to sqrt(n) for efficiency
        for i in range(2, int(math.sqrt(n)) + 1):
            if n % i == 0:  # FIX: If divisible, NOT prime
                return False

        return True

    def gcd(self, a: int, b: int) -> int:
        """Find greatest common divisor using Euclidean algorithm."""
        # FIX: Correct assignment order
        while b != 0:
            temp = a % b
            a = b  # FIX: a becomes b
            b = temp  # b becomes remainder
        return abs(a)

    def power(self, base: float, exp: int) -> float:
        """Calculate base^exp."""
        # FIX: Handle negative exponents
        if exp == 0:
            return 1.0

        if exp < 0:
            # base^(-n) = 1 / base^n
            return 1.0 / self.power(base, -exp)

        result = 1.0
        for _ in range(exp):
            result *= base
        return result

    def fibonacci(self, n: int) -> int:
        """Get nth Fibonacci number (0-indexed)."""
        # FIX: Correct initial values and operation
        if n < 0:
            raise ValueError("Fibonacci not defined for negative numbers")

        if n == 0:
            return 0  # FIX: F(0) = 0

        if n == 1:
            return 1  # F(1) = 1

        a, b = 0, 1  # FIX: Start with F(0)=0, F(1)=1

        for _ in range(2, n + 1):
            a, b = b, a + b  # FIX: Add, not subtract

        return b

    def lcm(self, a: int, b: int) -> int:
        """Find least common multiple."""
        if a == 0 or b == 0:
            return 0
        return abs(a * b) // self.gcd(a, b)

    def is_perfect_square(self, n: int) -> bool:
        """Check if n is a perfect square."""
        if n < 0:
            return False
        sqrt_n = int(math.sqrt(n))
        return sqrt_n * sqrt_n == n

    def sum_of_divisors(self, n: int) -> int:
        """Sum of all divisors of n (including 1 and n)."""
        if n <= 0:
            return 0

        divisors_sum = 0
        for i in range(1, int(math.sqrt(n)) + 1):
            if n % i == 0:
                divisors_sum += i
                if i != n // i:  # Avoid counting square root twice
                    divisors_sum += n // i

        return divisors_sum
