#!/usr/bin/env python3
"""
Create Summary Table from Evaluation Results
=============================================

This script generates a concise markdown table summarizing evaluation results.

Usage:
    python create_summary_table.py [results_dir]

    If no directory is provided, uses the most recent run in results/

Output:
    Creates SUMMARY_TABLE.md in the results directory with:
    - Overall pass rates by prompt
    - Average LOC, complexity, tokens, response time
    - Best performers across metrics

This is a lightweight alternative to visualize.py (which requires matplotlib/pandas).
"""

import json
from pathlib import Path
import sys

def load_results(results_dir: str):
    """Load summary results."""
    summary_path = Path(results_dir) / "summary.json"
    if not summary_path.exists():
        print(f"Error: {summary_path} not found")
        return None

    with open(summary_path, 'r') as f:
        return json.load(f)

def create_summary_table(summary: dict, output_path: Path):
    """Create a markdown table summary."""
    agg_data = summary['aggregated']

    # Create markdown table
    markdown = "# Evaluation Results Summary\n\n"
    markdown += f"**Generated**: {summary['timestamp']}\n\n"
    markdown += f"**Total Evaluations**: {summary['total_runs']}\n\n"

    markdown += "## Results by Prompt\n\n"
    markdown += "| Prompt | Model | Pass Rate | Avg LOC | Complexity | Tokens | Response Time | Errors |\n"
    markdown += "|--------|-------|-----------|---------|------------|--------|---------------|--------|\n"

    for key, data in agg_data.items():
        markdown += f"| {data['prompt']} | {data['model']} | "
        markdown += f"{data['avg_pass_rate']:.1f}% | "
        markdown += f"{data['avg_loc']:.1f} | "
        markdown += f"{data['avg_complexity']:.2f} | "
        markdown += f"{data['avg_tokens']:.0f} | "
        markdown += f"{data['avg_response_time']:.2f}s | "
        markdown += f"{data['errors']} |\n"

    markdown += "\n## Best Performers\n\n"

    # Find best performers
    best_pass_rate = max(agg_data.values(), key=lambda x: x['avg_pass_rate'])
    best_efficiency = min(agg_data.values(), key=lambda x: x['avg_tokens'])
    best_speed = min(agg_data.values(), key=lambda x: x['avg_response_time'])

    markdown += f"**Highest Pass Rate**: {best_pass_rate['prompt']} ({best_pass_rate['avg_pass_rate']:.1f}%)\n\n"
    markdown += f"**Most Efficient**: {best_efficiency['prompt']} ({best_efficiency['avg_tokens']:.0f} tokens)\n\n"
    markdown += f"**Fastest**: {best_speed['prompt']} ({best_speed['avg_response_time']:.2f}s)\n\n"

    # Write to file
    with open(output_path, 'w') as f:
        f.write(markdown)

    print(markdown)
    print(f"\n✓ Saved summary to: {output_path}")

def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        # Find most recent results directory
        results_dir = Path("results")
        if not results_dir.exists():
            print("Error: No results directory found")
            return

        runs = sorted(results_dir.glob("run_*"), key=lambda x: x.name, reverse=True)
        if not runs:
            print("Error: No evaluation runs found")
            return

        latest_run = runs[0]
        print(f"Using latest run: {latest_run.name}")
    else:
        latest_run = Path(sys.argv[1])

    summary = load_results(latest_run)
    if summary:
        output_path = latest_run / "SUMMARY_TABLE.md"
        create_summary_table(summary, output_path)

if __name__ == "__main__":
    main()
