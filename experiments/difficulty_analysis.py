#!/usr/bin/env python3
"""
Challenge Difficulty Analysis
==============================

Research Question: Which challenges are hardest for AI agents?

This analysis groups results by challenge difficulty and category
to identify where AI agents struggle most.
"""

import json
from pathlib import Path
from collections import defaultdict

def load_combined_results():
    """Load combined baseline results."""
    path = Path("results/run_combined_baseline/summary.json")
    with open(path) as f:
        return json.load(f)

def analyze_by_difficulty(data):
    """Analyze pass rates by challenge difficulty."""
    # Load challenge metadata
    import yaml
    with open('config/config.yaml') as f:
        config = yaml.safe_load(f)

    # Map challenge IDs to difficulty
    challenge_difficulty = {}
    challenge_category = {}
    for challenge in config['challenges']:
        if 'status' in challenge and challenge['status'] == 'placeholder':
            continue
        challenge_difficulty[challenge['id']] = challenge['difficulty']
        challenge_category[challenge['id']] = challenge['category']

    # Group results by prompt and difficulty
    results_by_prompt_difficulty = defaultdict(lambda: defaultdict(list))

    for result in data['results']:
        prompt = result['prompt_name']
        challenge_id = result['challenge_id']
        pass_rate = result['evaluation']['test_pass_rate']

        if challenge_id in challenge_difficulty:
            difficulty = challenge_difficulty[challenge_id]
            results_by_prompt_difficulty[prompt][difficulty].append(pass_rate)

    # Calculate averages
    print("="*80)
    print("DIFFICULTY ANALYSIS")
    print("="*80)
    print()

    for prompt in ['anthropic_sonnet', 'claude_code', 'cursor_agent']:
        print(f"\n{prompt.upper().replace('_', ' ')}")
        print("-"*80)
        for difficulty in ['easy', 'medium', 'hard']:
            if difficulty in results_by_prompt_difficulty[prompt]:
                rates = results_by_prompt_difficulty[prompt][difficulty]
                avg = sum(rates) / len(rates) if rates else 0
                count = len(rates)
                print(f"  {difficulty.capitalize():8}: {avg:5.1f}% avg ({count} challenges)")

    print("\n" + "="*80)
    print("KEY FINDINGS:")
    print("="*80)

    # Find hardest challenges (lowest average across all prompts)
    challenge_scores = defaultdict(list)
    for result in data['results']:
        challenge_id = result['challenge_id']
        pass_rate = result['evaluation']['test_pass_rate']
        challenge_scores[challenge_id].append(pass_rate)

    challenge_avgs = {
        cid: sum(scores) / len(scores)
        for cid, scores in challenge_scores.items()
    }

    hardest = sorted(challenge_avgs.items(), key=lambda x: x[1])[:5]
    print("\nHARDEST CHALLENGES (lowest avg pass rate across all prompts):")
    for cid, avg in hardest:
        difficulty = challenge_difficulty.get(cid, 'unknown')
        category = challenge_category.get(cid, 'unknown')
        print(f"  - {cid}: {avg:.1f}% ({difficulty}, {category})")

    easiest = sorted(challenge_avgs.items(), key=lambda x: x[1], reverse=True)[:5]
    print("\nEASIEST CHALLENGES (highest avg pass rate across all prompts):")
    for cid, avg in easiest:
        difficulty = challenge_difficulty.get(cid, 'unknown')
        category = challenge_category.get(cid, 'unknown')
        print(f"  - {cid}: {avg:.1f}% ({difficulty}, {category})")

def analyze_by_category(data):
    """Analyze pass rates by challenge category."""
    import yaml
    with open('config/config.yaml') as f:
        config = yaml.safe_load(f)

    challenge_category = {}
    for challenge in config['challenges']:
        if 'status' in challenge and challenge['status'] == 'placeholder':
            continue
        challenge_category[challenge['id']] = challenge['category']

    results_by_prompt_category = defaultdict(lambda: defaultdict(list))

    for result in data['results']:
        prompt = result['prompt_name']
        challenge_id = result['challenge_id']
        pass_rate = result['evaluation']['test_pass_rate']

        if challenge_id in challenge_category:
            category = challenge_category[challenge_id]
            results_by_prompt_category[prompt][category].append(pass_rate)

    print("\n\n" + "="*80)
    print("CATEGORY ANALYSIS")
    print("="*80)
    print()

    # Get all unique categories
    all_categories = set()
    for categories in results_by_prompt_category.values():
        all_categories.update(categories.keys())

    for prompt in ['anthropic_sonnet', 'claude_code', 'cursor_agent']:
        print(f"\n{prompt.upper().replace('_', ' ')}")
        print("-"*80)
        for category in sorted(all_categories):
            if category in results_by_prompt_category[prompt]:
                rates = results_by_prompt_category[prompt][category]
                avg = sum(rates) / len(rates) if rates else 0
                count = len(rates)
                print(f"  {category:20}: {avg:5.1f}% avg ({count} challenges)")

if __name__ == "__main__":
    data = load_combined_results()
    analyze_by_difficulty(data)
    analyze_by_category(data)
    print("\n" + "="*80)
    print("ANALYSIS COMPLETE")
    print("="*80)
