import subprocess
import tempfile
import os
from pathlib import Path
from typing import Dict, Any
from dataclasses import dataclass
import radon.complexity as radon_cc
from radon.metrics import mi_visit

@dataclass
class EvaluationResult:
    """Results from evaluating generated code."""
    tests_passed: int
    tests_failed: int
    test_pass_rate: float
    execution_error: str = None
    cyclomatic_complexity: float = 0.0
    maintainability_index: float = 0.0
    lines_of_code: int = 0
    test_output: str = ""

class CodeEvaluator:
    """Evaluates generated code quality and correctness."""

    def evaluate(self, generated_code: str, test_file_path: str, challenge_dir: str) -> EvaluationResult:
        """
        Evaluate generated code against test cases.

        Args:
            generated_code: The AI-generated solution code
            test_file_path: Path to the test file
            challenge_dir: Directory containing the challenge

        Returns:
            EvaluationResult with metrics
        """
        # Create temporary directory for testing
        with tempfile.TemporaryDirectory() as tmp_dir:
            # Write solution to temp file
            solution_path = os.path.join(tmp_dir, "solution.py")
            with open(solution_path, 'w') as f:
                f.write(generated_code)

            # Copy test file to temp directory
            test_tmp_path = os.path.join(tmp_dir, "test_solution.py")
            with open(test_file_path, 'r') as f:
                test_content = f.read()
            with open(test_tmp_path, 'w') as f:
                f.write(test_content)

            # Run pytest
            test_result = self._run_tests(tmp_dir)

            # Calculate code quality metrics
            complexity = self._calculate_complexity(generated_code)
            maintainability = self._calculate_maintainability(generated_code)
            loc = self._count_lines(generated_code)

            return EvaluationResult(
                tests_passed=test_result['passed'],
                tests_failed=test_result['failed'],
                test_pass_rate=test_result['pass_rate'],
                execution_error=test_result['error'],
                cyclomatic_complexity=complexity,
                maintainability_index=maintainability,
                lines_of_code=loc,
                test_output=test_result['output']
            )

    def _run_tests(self, test_dir: str) -> Dict[str, Any]:
        """Run pytest and parse results."""
        try:
            result = subprocess.run(
                ['pytest', test_dir, '-v', '--tb=short'],
                capture_output=True,
                text=True,
                timeout=10
            )

            output = result.stdout + result.stderr

            # Parse pytest output
            passed = output.count(' PASSED')
            failed = output.count(' FAILED')
            total = passed + failed

            pass_rate = (passed / total * 100) if total > 0 else 0

            return {
                'passed': passed,
                'failed': failed,
                'pass_rate': pass_rate,
                'error': None if result.returncode == 0 else "Tests failed",
                'output': output
            }

        except subprocess.TimeoutExpired:
            return {
                'passed': 0,
                'failed': 0,
                'pass_rate': 0,
                'error': "Timeout: Tests took too long",
                'output': "Timeout"
            }
        except Exception as e:
            return {
                'passed': 0,
                'failed': 0,
                'pass_rate': 0,
                'error': str(e),
                'output': str(e)
            }

    def _calculate_complexity(self, code: str) -> float:
        """Calculate average cyclomatic complexity."""
        try:
            results = radon_cc.cc_visit(code)
            if not results:
                return 0.0
            total_complexity = sum(r.complexity for r in results)
            return total_complexity / len(results)
        except (SyntaxError, ValueError, TypeError) as e:
            # Log warning but don't fail - code might still be functional
            print(f"Warning: Could not calculate complexity: {type(e).__name__}")
            return 0.0

    def _calculate_maintainability(self, code: str) -> float:
        """Calculate maintainability index (0-100, higher is better)."""
        try:
            return mi_visit(code, False)
        except (SyntaxError, ValueError, TypeError) as e:
            # Log warning but don't fail - code might still be functional
            print(f"Warning: Could not calculate maintainability: {type(e).__name__}")
            return 0.0

    def _count_lines(self, code: str) -> int:
        """Count non-empty, non-comment lines of code."""
        lines = code.split('\n')
        loc = 0
        for line in lines:
            stripped = line.strip()
            if stripped and not stripped.startswith('#'):
                loc += 1
        return loc
