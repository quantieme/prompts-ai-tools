"""
Performance evaluation for generated code.
Measures execution time and memory usage.
"""

import subprocess
import tempfile
import os
import time
from typing import Dict, Any
from dataclasses import dataclass

@dataclass
class PerformanceMetrics:
    """Performance metrics for code execution."""
    execution_time: float  # seconds
    memory_usage: float  # MB
    time_complexity_estimate: str  # e.g. "O(n)", "O(log n)"
    passed: bool
    error: str = None

class PerformanceEvaluator:
    """Evaluate performance characteristics of generated code."""

    def evaluate_performance(self, code: str, test_inputs: list) -> PerformanceMetrics:
        """
        Run performance tests on generated code.

        Args:
            code: The generated code to test
            test_inputs: List of test inputs of increasing size

        Returns:
            PerformanceMetrics with timing and complexity estimates
        """
        times = []
        sizes = []

        try:
            for test_size, test_input in test_inputs:
                exec_time = self._time_execution(code, test_input)
                if exec_time is None:
                    return PerformanceMetrics(
                        execution_time=0,
                        memory_usage=0,
                        time_complexity_estimate="Unknown",
                        passed=False,
                        error="Execution failed"
                    )

                times.append(exec_time)
                sizes.append(test_size)

            # Estimate complexity from timing ratios
            complexity = self._estimate_complexity(sizes, times)
            avg_time = sum(times) / len(times)

            return PerformanceMetrics(
                execution_time=avg_time,
                memory_usage=0,  # TODO: Implement memory profiling
                time_complexity_estimate=complexity,
                passed=True
            )

        except Exception as e:
            return PerformanceMetrics(
                execution_time=0,
                memory_usage=0,
                time_complexity_estimate="Unknown",
                passed=False,
                error=str(e)
            )

    def _time_execution(self, code: str, test_input: str) -> float:
        """Time the execution of code with given input."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            test_file = os.path.join(tmp_dir, "perf_test.py")

            # Write code with timing wrapper
            test_code = f"""
import time
{code}

start = time.perf_counter()
{test_input}
end = time.perf_counter()
print(end - start)
"""

            with open(test_file, 'w') as f:
                f.write(test_code)

            try:
                result = subprocess.run(
                    ['python', test_file],
                    capture_output=True,
                    text=True,
                    timeout=10
                )

                if result.returncode == 0:
                    return float(result.stdout.strip())
                return None

            except (subprocess.TimeoutExpired, ValueError):
                return None

    def _estimate_complexity(self, sizes: list, times: list) -> str:
        """
        Estimate time complexity from size/time pairs.

        Uses growth rate analysis to estimate Big-O complexity.
        """
        if len(sizes) < 2:
            return "Unknown"

        # Calculate growth ratios
        size_ratios = []
        time_ratios = []

        for i in range(1, len(sizes)):
            if sizes[i-1] > 0 and times[i-1] > 0:
                size_ratio = sizes[i] / sizes[i-1]
                time_ratio = times[i] / times[i-1]
                size_ratios.append(size_ratio)
                time_ratios.append(time_ratio)

        if not time_ratios:
            return "Unknown"

        avg_time_ratio = sum(time_ratios) / len(time_ratios)
        avg_size_ratio = sum(size_ratios) / len(size_ratios)

        # Classify based on growth rate
        if avg_time_ratio < avg_size_ratio ** 0.3:
            return "O(log n)"
        elif avg_time_ratio < avg_size_ratio * 0.5:
            return "O(sqrt n)"
        elif avg_time_ratio < avg_size_ratio * 1.5:
            return "O(n)"
        elif avg_time_ratio < avg_size_ratio ** 1.5 * 1.5:
            return "O(n log n)"
        elif avg_time_ratio < avg_size_ratio ** 2 * 1.5:
            return "O(n^2)"
        else:
            return "O(n^3) or worse"
