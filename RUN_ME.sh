#!/bin/bash

echo "=================================="
echo "AI AGENT EVALUATOR"
echo "=================================="
echo ""

# Check if .env exists
if [ ! -f config/.env ]; then
    echo "❌ ERROR: config/.env not found!"
    echo ""
    echo "Please follow these steps:"
    echo "1. Read GET_API_KEYS.md to get your API keys"
    echo "2. Add them to config/.env"
    echo ""
    echo "Quick setup:"
    echo "  cp config/.env.example config/.env"
    echo "  nano config/.env  # Add your keys"
    echo ""
    exit 1
fi

# Check if keys are set
source config/.env
if [ "$OPENAI_API_KEY" = "your_openai_key_here" ] || [ -z "$OPENAI_API_KEY" ]; then
    echo "❌ ERROR: OpenAI API key not set!"
    echo "Edit config/.env and add your OpenAI API key"
    echo "See GET_API_KEYS.md for instructions"
    exit 1
fi

if [ "$ANTHROPIC_API_KEY" = "your_anthropic_key_here" ] || [ -z "$ANTHROPIC_API_KEY" ]; then
    echo "❌ ERROR: Anthropic API key not set!"
    echo "Edit config/.env and add your Anthropic API key"
    echo "See GET_API_KEYS.md for instructions"
    exit 1
fi

echo "✅ API keys configured"
echo ""

# Run verification
echo "Running setup verification..."
python verify_setup.py
if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Setup verification failed!"
    echo "Please fix the issues above and try again"
    exit 1
fi

echo ""
echo "=================================="
echo "Starting Evaluation..."
echo "=================================="
echo "This will take 15-20 minutes and cost ~$2-3 (using Claude Haiku)"
echo ""
read -p "Press ENTER to continue or Ctrl+C to cancel..."

# Run evaluation
python main.py

if [ $? -eq 0 ]; then
    echo ""
    echo "=================================="
    echo "✅ Evaluation Complete!"
    echo "=================================="
    echo ""
    echo "Next steps:"
    echo "1. View results: cat results/run_*/REPORT.txt"
    echo "2. Generate summary table: python create_summary_table.py results/run_*"
    echo "3. View summary: cat results/run_*/SUMMARY_TABLE.md"
    echo ""
else
    echo ""
    echo "❌ Evaluation failed. Check the errors above."
    exit 1
fi
