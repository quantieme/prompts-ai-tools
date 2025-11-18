# AI Agent Prompt Evaluator

A research framework for systematically evaluating AI coding agent prompts across diverse programming challenges.

---

## Overview

**Research Question**: Which system prompt makes AI write better code?

We test 3 industry prompts (Cursor, Claude Code, Anthropic Sonnet) across 25 coding challenges, measuring:
- **Correctness** (test pass rate) - primary metric
- Code quality (LOC, complexity, maintainability)
- Efficiency (tokens, response time)

**Key Finding**: Anthropic Sonnet achieves 75.1% pass rate, outperforming other prompts.

---

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Get API Key
Sign up at https://console.anthropic.com/ and get an API key.

### 3. Configure
```bash
cp config/.env.example config/.env
# Edit config/.env and add your ANTHROPIC_API_KEY
```

### 4. Verify Setup
```bash
python verify_setup.py
```

### 5. Run Evaluation
```bash
python main.py
```

**Time**: 15-20 minutes | **Output**: `results/run_YYYYMMDD_HHMMSS/`

---

## 📖 Documentation

- **[SETUP.md](SETUP.md)** - Complete setup guide with troubleshooting
- **[DESIGN.md](DESIGN.md)** - System architecture and implementation
- **[BASELINE_RESULTS.md](BASELINE_RESULTS.md)** - Evaluation results and analysis

---

## Project Structure

```
ai-agent-evaluator/
├── main.py                    # Run this to evaluate prompts
├── verify_setup.py            # Check if setup is correct
├── create_summary_table.py    # Generate result tables
│
├── config/
│   ├── config.yaml            # Configure prompts/models/challenges
│   └── .env                   # Your API keys (create from .env.example)
│
├── prompts/                   # System prompts to evaluate
│   ├── cursor_prompt.txt
│   ├── claude-code-system-prompt.txt
│   └── anthropic_prompt.txt
│
├── challenges/                # 25 coding challenges
│   └── challenge_XXX_name/
│       ├── description.md     # Problem statement
│       ├── starter_code.py    # Optional boilerplate
│       └── test_solution.py   # Test suite (10-15 tests)
│
├── runners/                   # API integrations
│   ├── anthropic_runner.py
│   └── openai_runner.py
│
├── evaluators/                # Code evaluation
│   └── code_evaluator.py      # Runs tests, calculates metrics
│
├── experiments/               # Research experiments
│   └── difficulty_analysis.py
│
└── results/                   # Evaluation outputs
    └── run_YYYYMMDD_HHMMSS/
        ├── summary.json       # Aggregated results
        ├── REPORT.txt         # Human-readable report
        └── *.json, *.py       # Individual evaluations
```

---

## How It Works

### Evaluation Process

For each (prompt, model, challenge):

1. **API Call**: Send system_prompt + challenge to AI model
2. **Code Extraction**: Extract Python code from AI response
3. **Test Execution**: Run pytest on generated code
4. **Metric Collection**: Calculate pass rate, LOC, complexity, etc.
5. **Save Results**: Store to `results/` directory

### Example

```python
# Input
Prompt: "You are Claude Code..."
Challenge: "Implement binary search"

# AI generates code
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        # ...

# Evaluation runs tests
✓ test_basic_search()
✓ test_not_found()
✓ test_empty_array()
# ... 9/9 tests passed

# Output
Pass Rate: 100%
LOC: 15
Complexity: 3.5
Tokens: 450
```

---

## Evaluation Metrics

### Primary Metric: Correctness

**Test Pass Rate** = (tests_passed / total_tests) × 100

This is our main evaluation metric.

### Secondary Metrics: Code Quality

We **collect** these but focus less on deep analysis:
- **Lines of Code**: Non-empty, non-comment lines
- **Cyclomatic Complexity**: Control flow complexity (1-5 simple, 6-10 moderate, 11+ complex)
- **Maintainability Index**: 0-100 score (higher = better)

### Efficiency Metrics

- **Tokens Used**: API tokens consumed
- **Response Time**: API latency (seconds)

---

## Current Results

From our baseline evaluation (25 challenges × 3 prompts):

| Prompt | Pass Rate | LOC | Complexity | Tokens | Time |
|--------|-----------|-----|------------|--------|------|
| **Anthropic Sonnet** | **75.1%** 🏆 | 68.5 | 2.81 | 11,310 | 12.08s |
| **Claude Code** | 73.4% | **49.1** ✅ | 2.68 | **4,423** ✅ | **9.46s** ✅ |
| **Cursor Agent** | 57.4% | 72.5 | **2.07** ✅ | 11,640 | 14.05s |

**Key Findings**:
- Anthropic Sonnet has highest correctness
- Claude Code is most efficient (62% fewer tokens, fastest)
- Trade-off between correctness and efficiency

See [BASELINE_RESULTS.md](BASELINE_RESULTS.md) for detailed analysis.

---

## Challenge Categories

| Category | Count | Status |
|----------|-------|--------|
| **Basic** | 3 | ✅ Complete |
| **Algorithms** | 5 | ✅ Complete |
| **System Design** | 5 | ✅ Complete |
| **Debugging** | 6 | ✅ Complete |
| **Concurrency** | 1 | ✅ Complete |
| **Architecture** | 1 | ✅ Complete |
| **Data Engineering** | 1 | ✅ Complete |
| **Optimization** | 1 | ✅ Complete |
| **Refactoring** | 1 | ✅ Complete |
| **Placeholders** | 3 | 📝 Description only |

**Total**: 25 complete challenges with 300+ test cases

### Example Challenges

**Easy**:
- Binary Search Implementation
- Debug Shopping Cart
- Fix Off-by-One Errors

**Medium**:
- REST API Design
- LRU Cache
- Rate Limiter
- Data Processing Pipeline
- Dynamic Programming

**Hard**:
- Async Web Scraper
- Dependency Injection Container
- Database Schema & Query Builder

---

## Usage Examples

### Basic Evaluation

```bash
# Run full baseline (3 prompts × 25 challenges)
python main.py

# View results
cat results/run_*/REPORT.txt

# Generate summary table
python create_summary_table.py results/run_*
```

### Testing a Single Prompt

Edit `config/config.yaml` to comment out other prompts:

```yaml
prompts:
  - name: "anthropic_sonnet"
    file: "prompts/anthropic_prompt.txt"
    description: "Anthropic Sonnet 4.5 Prompt"

  # - name: "cursor_agent"  # Commented out
  # - name: "claude_code"   # Commented out
```

Then run:
```bash
python main.py  # Only tests anthropic_sonnet
```

### Adding Your Own Prompt

1. Create `prompts/my_prompt.txt`:
   ```
   You are an expert programmer.
   Write clean, efficient Python code.
   Always include docstrings and type hints.
   ```

2. Add to `config/config.yaml`:
   ```yaml
   prompts:
     - name: "my_prompt"
       file: "prompts/my_prompt.txt"
       description: "My Custom Prompt"
   ```

3. Run evaluation:
   ```bash
   python main.py
   ```

---

## Research Capabilities

### 1. Baseline Evaluation
Compare prompts across all challenges.
```bash
python main.py
```

### 2. Difficulty Analysis
Analyze which challenges are hardest for AI.
```bash
python experiments/difficulty_analysis.py
```

**Key findings**:
- Easy challenges: 92.5% pass rate
- Medium challenges: 72.4% pass rate
- Hard challenges: 53.3% pass rate
- Algorithms easiest (93-95%), async/concurrency hardest (0%)

---

## Adding Components

### Adding a Challenge

1. Create directory structure:
   ```bash
   mkdir challenges/challenge_026_my_challenge
   cd challenges/challenge_026_my_challenge
   ```

2. Create files:
   - `description.md` - Problem statement
   - `starter_code.py` - Optional boilerplate
   - `test_solution.py` - Test suite (10+ tests)

3. Add to `config/config.yaml`:
   ```yaml
   challenges:
     - id: "challenge_026_my_challenge"
       name: "My Challenge"
       category: "algorithms"
       difficulty: "medium"
   ```

4. Test it:
   ```bash
   pytest challenges/challenge_026_my_challenge/test_solution.py -v
   ```

See [DESIGN.md](DESIGN.md) for detailed instructions.

---

## Requirements

### System
- Python 3.8+
- pip
- ~500MB disk space

### Dependencies
- `anthropic` - Anthropic API client
- `openai` - OpenAI API client (optional)
- `pytest` - Test runner
- `radon` - Code quality metrics
- `python-dotenv` - Environment variables
- `pandas` - Data analysis
- `pyyaml` - Configuration

Install with:
```bash
pip install -r requirements.txt              # Latest versions
pip install -r requirements-pinned.txt       # Exact versions (reproducibility)
```

### API Keys
- **Required**: Anthropic API key (free $5 credit for new accounts)
- **Optional**: OpenAI API key (for GPT model testing)

Get keys:
- Anthropic: https://console.anthropic.com/settings/keys
- OpenAI: https://platform.openai.com/api-keys

---

## Troubleshooting

### "API key not set"
```bash
# Check if .env exists
ls config/.env

# If missing, create it
cp config/.env.example config/.env
nano config/.env  # Add your key
```

### "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### "Tests failing but code looks correct"
```bash
# Check generated code
cat results/run_*/challenge_XXX_*.py

# Run tests manually
pytest challenges/challenge_XXX/test_solution.py -v
```

### Setup verification fails
```bash
python verify_setup.py
# Fix any ❌ errors shown
```

See [SETUP.md](SETUP.md) for complete troubleshooting guide.

---

## Development

### Project Goals
1. Systematically evaluate AI coding prompts
2. Identify what makes prompts effective
3. Enable data-driven prompt engineering
4. Provide reproducible research framework

### Design Principles
- **Modular**: Easy to add prompts, models, challenges
- **Reproducible**: Fixed dependencies, clear procedures
- **Transparent**: All code and results saved
- **Extensible**: Plugin architecture for new components

### Code Quality
- Type hints where helpful
- Dataclasses for structured data
- Clear separation of concerns (runners, evaluators, orchestrator)
- Comprehensive error handling

---

## Research Use Cases

This framework enables:

1. **Prompt Comparison**: Which prompt works best?
2. **Prompt Engineering**: Test variations systematically
3. **Model Comparison**: How do Claude vs GPT perform?
4. **Challenge Analysis**: What makes problems hard for AI?
5. **Ablation Studies**: Which prompt components matter? (future work)
6. **Transfer Learning**: Do prompts transfer across models? (future work)

---

## Related Work

### Source of Prompts
This project uses prompts from the [system-prompts-and-models-of-ai-tools](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools) repository, which collects system prompts from 30+ AI coding tools.

### Prompts Evaluated
- **Cursor Agent**: From Cursor IDE
- **Claude Code**: From Claude Code assistant
- **Anthropic Sonnet**: From Anthropic's Claude Sonnet 4.5

---

## Contributing

Contributions welcome! Priority areas:

1. **More Challenges**: Add diverse coding problems
2. **More Prompts**: Test additional AI agent prompts
3. **Model Support**: Add Gemini, Mistral, etc.
4. **Analysis Tools**: Better visualization and statistics
5. **Documentation**: Improve clarity and examples

---

## Citation

If you use this framework in research:

```bibtex
@software{ai_agent_evaluator_2025,
  title={AI Agent Prompt Evaluator: A Framework for Systematic Prompt Engineering},
  year={2025},
  url={https://github.com/yourusername/ai-agent-evaluator}
}
```

---

## License

MIT License - See LICENSE file for details

---

## Acknowledgments

- System prompts sourced from [system-prompts-and-models-of-ai-tools](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools)
- Built with Anthropic Claude API and OpenAI GPT API
- Test framework powered by pytest
- Code quality metrics from radon

---

**Ready to evaluate AI prompts? Start with [SETUP.md](SETUP.md)**
