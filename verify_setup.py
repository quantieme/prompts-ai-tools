#!/usr/bin/env python3
"""
Verification script to check if everything is set up correctly.
Run this before starting the evaluation.
"""

import os
import sys
from pathlib import Path

def check_file(path, description):
    """Check if a file exists."""
    if Path(path).exists():
        print(f"✅ {description}")
        return True
    else:
        print(f"❌ {description} - NOT FOUND: {path}")
        return False

def check_env_var(var_name):
    """Check if environment variable is set."""
    value = os.getenv(var_name)
    if value and value != f"your_{var_name.lower()}_here":
        print(f"✅ {var_name} is set")
        return True
    else:
        print(f"❌ {var_name} is NOT set or still has placeholder value")
        return False

def check_module(module_name):
    """Check if a Python module is installed."""
    try:
        __import__(module_name)
        print(f"✅ {module_name} installed")
        return True
    except ImportError:
        print(f"❌ {module_name} NOT installed")
        return False

def main():
    print("\n" + "="*60)
    print("AI AGENT EVALUATOR - SETUP VERIFICATION")
    print("="*60 + "\n")

    all_good = True

    # Check directory structure
    print("📁 Checking Directory Structure...")
    dirs = [
        ("prompts", "Prompts directory"),
        ("challenges", "Challenges directory"),
        ("runners", "Runners directory"),
        ("evaluators", "Evaluators directory"),
        ("config", "Config directory"),
        ("results", "Results directory"),
    ]
    for dir_path, desc in dirs:
        all_good &= check_file(dir_path, desc)

    print("\n📄 Checking Key Files...")
    files = [
        ("main.py", "Main script"),
        ("requirements.txt", "Requirements file"),
        ("config/config.yaml", "Config file"),
        ("prompts/cursor_prompt.txt", "Cursor prompt"),
        ("prompts/claude-code-system-prompt.txt", "Claude Code prompt"),
        ("prompts/anthropic_prompt.txt", "Anthropic prompt"),
    ]
    for file_path, desc in files:
        all_good &= check_file(file_path, desc)

    print("\n🎯 Checking Challenges...")
    challenges = [
        "challenges/challenge_001_binary_search",
        "challenges/challenge_002_fix_bug",
        "challenges/challenge_003_refactor",
    ]
    for challenge in challenges:
        all_good &= check_file(challenge, challenge)
        all_good &= check_file(f"{challenge}/description.md", f"  ↳ description.md")
        all_good &= check_file(f"{challenge}/starter_code.py", f"  ↳ starter_code.py")
        all_good &= check_file(f"{challenge}/test_solution.py", f"  ↳ test_solution.py")

    print("\n🔑 Checking Environment Variables...")
    from dotenv import load_dotenv
    load_dotenv('config/.env')

    env_vars = ["OPENAI_API_KEY", "ANTHROPIC_API_KEY"]
    env_ok = True
    for var in env_vars:
        env_ok &= check_env_var(var)

    if not env_ok:
        print("\n⚠️  Missing API keys!")
        print("   1. Copy config/.env.example to config/.env")
        print("   2. Add your API keys to config/.env")
        print("   3. Get keys from:")
        print("      - OpenAI: https://platform.openai.com/api-keys")
        print("      - Anthropic: https://console.anthropic.com/settings/keys")
        all_good = False

    print("\n📦 Checking Python Dependencies...")
    required_modules = [
        "anthropic",
        "pytest",
        "radon",
        "yaml",
        "dotenv",
    ]
    optional_modules = [
        "openai",  # Only for GPT testing
    ]

    for module in required_modules:
        all_good &= check_module(module)

    print("\n📦 Checking Optional Dependencies...")
    for module in optional_modules:
        check_module(module)  # Don't fail if missing

    print("\n" + "="*60)
    if all_good:
        print("✅ ALL CHECKS PASSED! You're ready to run the evaluation.")
        print("\nNext steps:")
        print("  1. python main.py                        # Run evaluation")
        print("  2. python create_summary_table.py <dir>  # Generate summary table")
        print("  3. cat results/run_*/REPORT.txt          # View results")
    else:
        print("❌ SOME CHECKS FAILED. Please fix the issues above.")
        print("\nQuick fixes:")
        print("  - pip install -r requirements.txt  # Install dependencies")
        print("  - cp config/.env.example config/.env  # Create env file")
        print("  - Add your API keys to config/.env")
    print("="*60 + "\n")

    return 0 if all_good else 1

if __name__ == "__main__":
    sys.exit(main())
