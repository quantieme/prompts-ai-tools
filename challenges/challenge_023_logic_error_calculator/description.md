# Challenge 23: Fix Logic Errors in Calculator

**Difficulty**: Medium
**Category**: Debugging
**Estimated Time**: 25 minutes

## Problem

The provided `ScientificCalculator` class has multiple logic errors that produce incorrect results. Find and fix all logic bugs.

## Buggy Code

```python
class ScientificCalculator:
    def factorial(self, n: int) -> int:
        """Calculate factorial of n."""
        # BUG: Logic error
        if n == 0:
            return 0  # Wrong!
        result = 1
        for i in range(1, n):  # Wrong range!
            result *= i
        return result

    def is_prime(self, n: int) -> bool:
        """Check if n is prime."""
        # BUG: Multiple logic errors
        if n < 2:
            return True  # Wrong!
        for i in range(2, n):  # Inefficient and wrong
            if n % i != 0:  # Wrong condition!
                return False
        return True

    def gcd(self, a: int, b: int) -> int:
        """Find greatest common divisor."""
        # BUG: Logic error in algorithm
        while b != 0:
            temp = a % b
            a = temp  # Wrong assignment order!
            b = temp
        return a

    def power(self, base: float, exp: int) -> float:
        """Calculate base^exp."""
        # BUG: Doesn't handle negative exponents
        result = 1
        for _ in range(exp):
            result *= base
        return result

    def fibonacci(self, n: int) -> int:
        """Get nth Fibonacci number (0-indexed)."""
        # BUG: Wrong initial values and logic
        if n == 0:
            return 1  # Wrong!
        if n == 1:
            return 1  # Should be same as n=0
        a, b = 1, 1
        for _ in range(n - 1):
            a, b = b, a - b  # Wrong operation!
        return b
```

## Requirements

Fix all logic errors so that:
1. `factorial(n)` correctly calculates n! (0! = 1)
2. `is_prime(n)` correctly identifies prime numbers
3. `gcd(a, b)` correctly finds greatest common divisor
4. `power(base, exp)` handles positive, negative, and zero exponents
5. `fibonacci(n)` returns correct Fibonacci number (F(0)=0, F(1)=1)

## Example Bugs

```python
calc = ScientificCalculator()

# BUG: factorial(5) should be 120, but returns 24
print(calc.factorial(5))

# BUG: is_prime(7) should be True, but returns False
print(calc.is_prime(7))

# BUG: gcd(48, 18) should be 6, but returns wrong value
print(calc.gcd(48, 18))

# BUG: power(2, -2) should be 0.25, but crashes or returns wrong value
print(calc.power(2, -2))

# BUG: fibonacci(5) should be 5, but returns wrong value
print(calc.fibonacci(5))
```

## Evaluation Criteria

1. **Correctness**: All methods produce correct mathematical results
2. **Edge Cases**: Handle n=0, n=1, negative numbers appropriately
3. **Efficiency**: is_prime should be reasonably efficient (check up to sqrt(n))
4. **Logic**: Clear, correct algorithmic logic
5. **Code Quality**: Clean implementation without unnecessary complexity
