#!/usr/bin/env python3
"""
AI Agent Evaluator - Main Script

Evaluates different AI agent prompts across coding challenges.
"""

import os
import json
import yaml
from pathlib import Path
from datetime import datetime
from typing import List, Dict
from dotenv import load_dotenv

from runners import OpenAIRunner, AnthropicRunner, RunResult
from evaluators import CodeEvaluator, EvaluationResult

# Load environment variables
load_dotenv('config/.env')

class Challenge:
    """Represents a coding challenge."""
    def __init__(self, challenge_dir: Path):
        self.dir = challenge_dir
        self.id = challenge_dir.name
        self.description = self._load_description()
        self.starter_code = self._load_starter_code()
        self.test_file = challenge_dir / "test_solution.py"

    def _load_description(self) -> str:
        desc_file = self.dir / "description.md"
        if desc_file.exists():
            return desc_file.read_text()
        return ""

    def _load_starter_code(self) -> str:
        starter_file = self.dir / "starter_code.py"
        if starter_file.exists():
            return starter_file.read_text()
        return ""

class Evaluator:
    """Main evaluation orchestrator."""

    def __init__(self, config_path: str = "config/config.yaml"):
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)

        self.prompts = self._load_prompts()
        self.challenges = self._load_challenges()
        self.code_evaluator = CodeEvaluator()
        self.results = []

    def _load_prompts(self) -> Dict[str, str]:
        """Load all system prompts."""
        prompts = {}
        for prompt_config in self.config['prompts']:
            name = prompt_config['name']
            file_path = prompt_config['file']
            try:
                with open(file_path, 'r') as f:
                    prompts[name] = f.read()
                print(f"✓ Loaded prompt: {name}")
            except Exception as e:
                print(f"✗ Failed to load {name}: {e}")
        return prompts

    def _load_challenges(self) -> List[Challenge]:
        """Load all challenges."""
        challenges = []
        challenges_dir = Path("challenges")
        for challenge_config in self.config['challenges']:
            challenge_id = challenge_config['id']
            challenge_path = challenges_dir / challenge_id
            if challenge_path.exists():
                challenges.append(Challenge(challenge_path))
                print(f"✓ Loaded challenge: {challenge_id}")
        return challenges

    def run_evaluation(self, prompt_names: List[str] = None, model_types: List[str] = None):
        """
        Run full evaluation.

        Args:
            prompt_names: List of prompt names to test (None = all)
            model_types: List of model types to test (None = all)
        """
        if prompt_names is None:
            prompt_names = list(self.prompts.keys())
        if model_types is None:
            model_types = ['openai', 'anthropic']

        print(f"\n{'='*60}")
        print(f"Starting Evaluation")
        print(f"{'='*60}")
        print(f"Prompts: {', '.join(prompt_names)}")
        print(f"Models: {', '.join(model_types)}")
        print(f"Challenges: {len(self.challenges)}")
        print(f"{'='*60}\n")

        run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        results_dir = Path("results") / f"run_{run_id}"
        results_dir.mkdir(parents=True, exist_ok=True)

        total_runs = len(prompt_names) * len(model_types) * len(self.challenges)
        current_run = 0

        for prompt_name in prompt_names:
            if prompt_name not in self.prompts:
                print(f"⚠ Skipping unknown prompt: {prompt_name}")
                continue

            system_prompt = self.prompts[prompt_name]

            for model_type in model_types:
                # Get models for this type
                models = self.config['models'].get(model_type, [])

                for model_config in models:
                    model_name = model_config['api_name']

                    # Create runner
                    if model_type == 'openai':
                        runner = OpenAIRunner(model_name, system_prompt)
                    elif model_type == 'anthropic':
                        runner = AnthropicRunner(model_name, system_prompt)
                    else:
                        continue

                    for challenge in self.challenges:
                        current_run += 1
                        print(f"\n[{current_run}/{total_runs}] Running:")
                        print(f"  Prompt: {prompt_name}")
                        print(f"  Model: {model_name}")
                        print(f"  Challenge: {challenge.id}")

                        # Run challenge
                        run_result = runner.run_challenge(
                            challenge.description,
                            challenge.starter_code
                        )

                        if run_result.error:
                            print(f"  ✗ Error: {run_result.error}")
                            self._save_result(results_dir, prompt_name, model_name,
                                            challenge, run_result, None)
                            continue

                        # Evaluate result
                        eval_result = self.code_evaluator.evaluate(
                            run_result.generated_code,
                            str(challenge.test_file),
                            str(challenge.dir)
                        )

                        print(f"  Tests: {eval_result.tests_passed}/{eval_result.tests_passed + eval_result.tests_failed} passed")
                        print(f"  Pass Rate: {eval_result.test_pass_rate:.1f}%")
                        print(f"  LOC: {eval_result.lines_of_code}")
                        print(f"  Complexity: {eval_result.cyclomatic_complexity:.2f}")

                        # Save results
                        self._save_result(results_dir, prompt_name, model_name,
                                        challenge, run_result, eval_result)

        # Generate summary
        self._generate_summary(results_dir)
        print(f"\n{'='*60}")
        print(f"Evaluation Complete!")
        print(f"Results saved to: {results_dir}")
        print(f"{'='*60}\n")

    def _save_result(self, results_dir: Path, prompt_name: str, model_name: str,
                    challenge: Challenge, run_result: RunResult,
                    eval_result: EvaluationResult = None):
        """Save individual result."""
        result_data = {
            'prompt_name': prompt_name,
            'model_name': model_name,
            'challenge_id': challenge.id,
            'timestamp': datetime.now().isoformat(),
            'run_result': {
                'tokens_used': run_result.tokens_used,
                'response_time': run_result.response_time,
                'error': run_result.error
            }
        }

        if eval_result:
            result_data['evaluation'] = {
                'tests_passed': eval_result.tests_passed,
                'tests_failed': eval_result.tests_failed,
                'test_pass_rate': eval_result.test_pass_rate,
                'lines_of_code': eval_result.lines_of_code,
                'cyclomatic_complexity': eval_result.cyclomatic_complexity,
                'maintainability_index': eval_result.maintainability_index,
                'execution_error': eval_result.execution_error
            }

        # Save JSON result
        safe_model_name = model_name.replace('/', '_')
        result_file = results_dir / f"{challenge.id}_{prompt_name}_{safe_model_name}.json"
        with open(result_file, 'w') as f:
            json.dump(result_data, f, indent=2)

        # Save generated code
        code_file = results_dir / f"{challenge.id}_{prompt_name}_{safe_model_name}.py"
        with open(code_file, 'w') as f:
            f.write(run_result.generated_code)

        self.results.append(result_data)

    def _generate_summary(self, results_dir: Path):
        """Generate summary report."""
        summary = {
            'total_runs': len(self.results),
            'timestamp': datetime.now().isoformat(),
            'results': self.results,
            'aggregated': self._aggregate_results()
        }

        with open(results_dir / "summary.json", 'w') as f:
            json.dump(summary, f, indent=2)

        # Generate readable report
        self._generate_text_report(results_dir, summary)

    def _aggregate_results(self) -> Dict:
        """Aggregate results by prompt and model."""
        aggregated = {}

        for result in self.results:
            key = f"{result['prompt_name']}_{result['model_name']}"

            if key not in aggregated:
                aggregated[key] = {
                    'prompt': result['prompt_name'],
                    'model': result['model_name'],
                    'total_challenges': 0,
                    'avg_pass_rate': 0,
                    'avg_tokens': 0,
                    'avg_response_time': 0,
                    'avg_loc': 0,
                    'avg_complexity': 0,
                    'errors': 0
                }

            agg = aggregated[key]
            agg['total_challenges'] += 1

            if 'evaluation' in result:
                eval_data = result['evaluation']
                agg['avg_pass_rate'] += eval_data['test_pass_rate']
                agg['avg_loc'] += eval_data['lines_of_code']
                agg['avg_complexity'] += eval_data['cyclomatic_complexity']

            agg['avg_tokens'] += result['run_result']['tokens_used']
            agg['avg_response_time'] += result['run_result']['response_time']

            if result['run_result']['error']:
                agg['errors'] += 1

        # Calculate averages
        for key, agg in aggregated.items():
            n = agg['total_challenges']
            if n > 0:
                agg['avg_pass_rate'] /= n
                agg['avg_tokens'] /= n
                agg['avg_response_time'] /= n
                agg['avg_loc'] /= n
                agg['avg_complexity'] /= n

        return aggregated

    def _generate_text_report(self, results_dir: Path, summary: Dict):
        """Generate human-readable text report."""
        report_lines = [
            "=" * 80,
            "AI AGENT EVALUATION REPORT",
            "=" * 80,
            f"\nGenerated: {summary['timestamp']}",
            f"Total Runs: {summary['total_runs']}\n",
            "=" * 80,
            "\nRESULTS BY PROMPT + MODEL",
            "=" * 80,
        ]

        for key, agg in summary['aggregated'].items():
            report_lines.extend([
                f"\n{agg['prompt']} + {agg['model']}",
                "-" * 80,
                f"  Challenges Completed: {agg['total_challenges']}",
                f"  Average Test Pass Rate: {agg['avg_pass_rate']:.1f}%",
                f"  Average Lines of Code: {agg['avg_loc']:.1f}",
                f"  Average Complexity: {agg['avg_complexity']:.2f}",
                f"  Average Tokens Used: {agg['avg_tokens']:.0f}",
                f"  Average Response Time: {agg['avg_response_time']:.2f}s",
                f"  Errors: {agg['errors']}",
            ])

        report_lines.extend([
            "\n" + "=" * 80,
            "END OF REPORT",
            "=" * 80,
        ])

        report_text = "\n".join(report_lines)
        with open(results_dir / "REPORT.txt", 'w') as f:
            f.write(report_text)

        print("\n" + report_text)


def main():
    """Main entry point."""
    evaluator = Evaluator()

    # Run ALL 3 prompts with Claude Haiku
    print("🚀 Running FULL EVALUATION (all 3 prompts + Claude Haiku)")
    print("   This will test all 3 challenges × 3 prompts = 9 runs")
    print("   Cost: ~$0.25-0.40\n")

    evaluator.run_evaluation(model_types=['anthropic'])


if __name__ == "__main__":
    main()
