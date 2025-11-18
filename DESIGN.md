# System Design Documentation

Architecture and implementation details for the AI Agent Evaluator.

---

## Overview

The AI Agent Evaluator systematically tests AI coding agent prompts across diverse programming challenges. It measures **correctness** (primary focus) along with code quality and efficiency metrics.

**Research Question**: "Which system prompt makes AI write better code?"

**Primary Metric**: Test pass rate (correctness)
**Secondary Metrics**: Lines of code, cyclomatic complexity, maintainability index, API tokens, response time

---

## Architecture

### System Flow

```
┌─────────────────┐
│  config.yaml    │  ← Defines prompts, models, challenges
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    main.py      │  ← Orchestrates evaluation loop
└────────┬────────┘
         │
         ├─────► Load 3 prompts (from prompts/)
         ├─────► Load 25 challenges (from challenges/)
         ├─────► Load 1 model (Claude Haiku)
         │
         ▼
    For each combination (75 total):
         │
         ├─────► Runner: Call AI API
         │       (system_prompt + challenge_description)
         │       → Returns generated code
         │
         ├─────► Evaluator: Test & measure
         │       - Run pytest on generated code
         │       - Calculate quality metrics
         │       → Returns evaluation results
         │
         └─────► Save: JSON + code files
```

### Evaluation Process

For each (prompt, model, challenge):
1. **API Call**: Send system_prompt + challenge to AI
2. **Code Extraction**: Extract Python code from response
3. **Test Execution**: Run pytest on generated code
4. **Metric Collection**: Calculate LOC, complexity, etc.
5. **Save Results**: Store metrics and code to disk

---

## Components

### 1. Main Orchestrator (`main.py`)

**Classes:**

#### `Challenge`
Represents a single coding challenge.
```python
class Challenge:
    dir: Path                  # challenges/challenge_XXX_name/
    id: str                    # "challenge_001_binary_search"
    description: str           # From description.md
    starter_code: str          # From starter_code.py (optional)
    test_file: Path           # test_solution.py
```

#### `Evaluator`
Orchestrates the entire evaluation process.

**Key Methods:**
- `_load_prompts()` - Loads system prompts from prompts/
- `_load_challenges()` - Loads all challenges
- `run_evaluation()` - Main evaluation loop (3 prompts × 25 challenges)
- `_save_result()` - Saves individual evaluation result
- `_generate_summary()` - Aggregates results across all runs

**Main Loop** (lines 81-167):
```python
for prompt_name in prompt_names:
    for model_type in model_types:
        for model_config in models:
            for challenge in challenges:
                # 1. Call AI API
                run_result = runner.run_challenge(
                    challenge.description,
                    challenge.starter_code
                )

                # 2. Evaluate generated code
                eval_result = self.code_evaluator.evaluate(
                    run_result.generated_code,
                    str(challenge.test_file),
                    str(challenge.dir)
                )

                # 3. Save results
                self._save_result(...)
```

---

### 2. API Runners (`runners/`)

Handle communication with AI model APIs.

#### `BaseRunner` (base_runner.py)
Abstract base class defining the interface.

```python
@dataclass
class RunResult:
    generated_code: str      # Extracted Python code
    tokens_used: int         # API tokens consumed
    response_time: float     # API latency (seconds)
    error: str | None        # Error message if failed
```

#### `AnthropicRunner` (anthropic_runner.py)
Calls Anthropic API (Claude models).

**Process:**
1. Construct prompt: system_prompt + user_message(challenge)
2. Call `anthropic.messages.create()`
3. Extract code from response using regex
4. Count tokens and measure time
5. Return `RunResult`

**Code Extraction** (lines 40-55):
- Looks for ```python...``` markdown blocks
- Takes first code block found
- Falls back to entire response if no blocks

#### `OpenAIRunner` (openai_runner.py)
Calls OpenAI API (GPT models) - same pattern as Anthropic.

---

### 3. Code Evaluator (`evaluators/code_evaluator.py`)

Assesses generated code on **correctness** and collects quality metrics.

#### `EvaluationResult`
```python
@dataclass
class EvaluationResult:
    # PRIMARY METRIC - Correctness
    tests_passed: int              # Number of passed tests
    tests_failed: int              # Number of failed tests
    test_pass_rate: float          # 0-100% (main metric)
    execution_error: str           # Error if tests crashed

    # SECONDARY METRICS - Code Quality
    lines_of_code: int             # Non-empty, non-comment lines
    cyclomatic_complexity: float   # Average per function
    maintainability_index: float   # 0-100 (higher = better)

    test_output: str               # Full pytest output
```

#### `evaluate()` Method (lines 25-68)
Main evaluation function:

1. **Create temp directory** for isolated testing
2. **Write generated code** to solution.py
3. **Copy test file** to temp directory
4. **Run pytest** with 10-second timeout
5. **Parse test results** (count passed/failed)
6. **Calculate quality metrics**:
   - Lines of code (exclude comments)
   - Cyclomatic complexity (using radon)
   - Maintainability index (using radon)
7. **Return EvaluationResult**

#### `_run_tests()` Method (lines 70-112)
Runs pytest and parses results.

```python
result = subprocess.run(
    ['pytest', test_dir, '-v', '--tb=short'],
    capture_output=True,
    timeout=10  # 10 second timeout
)

# Parse output
passed = output.count(' PASSED')
failed = output.count(' FAILED')
pass_rate = (passed / total) * 100
```

#### Quality Metric Calculations

**Lines of Code** (lines 136-141):
```python
def _count_lines(self, code: str) -> int:
    """Count non-empty, non-comment lines."""
    lines = code.split('\n')
    loc = sum(1 for line in lines
              if line.strip() and not line.strip().startswith('#'))
    return loc
```

**Cyclomatic Complexity** (lines 114-125):
```python
def _calculate_complexity(self, code: str) -> float:
    """Average cyclomatic complexity per function."""
    results = radon_cc.cc_visit(code)
    if not results:
        return 0.0
    total = sum(r.complexity for r in results)
    return total / len(results)
```

**Maintainability Index** (lines 127-134):
```python
def _calculate_maintainability(self, code: str) -> float:
    """Maintainability index 0-100 (higher = better)."""
    return mi_visit(code, False)
```

---

### 4. Challenges (`challenges/`)

Each challenge is a self-contained directory with standardized structure.

#### Directory Structure
```
challenges/challenge_XXX_name/
├── description.md       # Problem statement
├── starter_code.py      # Optional boilerplate
└── test_solution.py     # Pytest test suite (10-15 tests)
```

#### `description.md` Format
```markdown
# Challenge XXX: Name

## Task
Clear description of what to implement.

## Requirements
- Function signatures
- Return values
- Complexity requirements

## Constraints
- Input ranges
- Time/space limits
```

#### `test_solution.py` Structure
Import the solution and test thoroughly:
```python
from solution import function_name

def test_basic():
    # Happy path

def test_edge_cases():
    # Empty, single element, etc.

def test_boundary():
    # Min/max values

def test_error_handling():
    # Invalid inputs
```

**Testing Coverage:**
- 10-15 tests per challenge
- Basic functionality
- Edge cases (empty, single element)
- Boundary conditions
- Error handling
- Performance (where applicable)

---

## Configuration (`config/config.yaml`)

Central configuration file defining what to evaluate.

### Current Configuration

```yaml
prompts:
  - name: "cursor_agent"
    file: "prompts/cursor_prompt.txt"
    description: "Cursor IDE Agent Prompt v2.0"

  - name: "claude_code"
    file: "prompts/claude-code-system-prompt.txt"
    description: "Claude Code System Prompt"

  - name: "anthropic_sonnet"
    file: "prompts/anthropic_prompt.txt"
    description: "Anthropic Sonnet 4.5 Prompt"

models:
  anthropic:
    - name: "claude-3-haiku"
      api_name: "claude-3-5-haiku-20241022"

  openai:
    - name: "gpt-4o-mini"
      api_name: "gpt-4o-mini"
    - name: "gpt-4o"
      api_name: "gpt-4o"

challenges:
  - id: "challenge_001_binary_search"
    name: "Binary Search Implementation"
    category: "algorithms"
    difficulty: "easy"
  # ... 24 more challenges

evaluation:
  timeout_seconds: 10
  enable_quality_metrics: true
```

---

## Metrics Explained

### Primary Metric: Correctness

**Test Pass Rate** = (tests_passed / total_tests) × 100

This is our **main evaluation metric**. A prompt with 90% pass rate generates functionally correct code 90% of the time.

**Example:**
```
Challenge: Binary Search
Tests: 9/9 passed
Pass Rate: 100%  ← HIGH CORRECTNESS
```

### Secondary Metrics: Code Quality

We **collect** these metrics but focus less on analyzing them:

#### Lines of Code (LOC)
Non-empty, non-comment lines.
- Lower is generally better (more concise)
- But not a primary concern

**Example:**
```python
# LOC = 3 (excludes comment and empty line)
def binary_search(arr, target):
    # Binary search implementation
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

#### Cyclomatic Complexity
Measures control flow complexity (if, while, for, etc.)
- 1-5: Simple
- 6-10: Moderate
- 11+: Complex

**Example:**
```python
# Complexity = 4
# (1 base + 1 while + 1 if + 1 elif)
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:        # +1
        mid = (left + right) // 2
        if arr[mid] == target:  # +1
            return mid
        elif arr[mid] < target: # +1
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

#### Maintainability Index
Holistic code quality score (0-100, higher = better)
- Combines complexity, LOC, and other factors
- 85-100: Highly maintainable
- 65-85: Maintainable
- <65: Difficult to maintain

### Efficiency Metrics

We **collect** these to understand cost/performance:

#### Tokens Used
Number of API tokens consumed.
- Measures efficiency of the prompt
- Lower = cheaper to run

#### Response Time
How long the API call took (seconds).
- Measures latency
- Lower = faster user experience

---

## Data Flow

### Input Sources
```
config.yaml ──┬──► 3 Prompts (cursor, claude_code, anthropic)
              ├──► 1 Model (claude-3-5-haiku)
              └──► 25 Challenges
                   │
                   ▼
              75 Combinations (3 × 1 × 25)
```

### Evaluation Pipeline
```
For each combination:

1. API Call
   ┌─────────────────────────────┐
   │ System Prompt + Challenge   │
   └──────────┬──────────────────┘
              │
              ▼
   ┌─────────────────────────────┐
   │ AI Model (Claude Haiku)     │
   └──────────┬──────────────────┘
              │
              ▼ Generated Code

2. Extraction
   ┌─────────────────────────────┐
   │ Extract code from markdown  │
   └──────────┬──────────────────┘
              │
              ▼ Python code

3. Testing
   ┌─────────────────────────────┐
   │ Run pytest (10s timeout)    │
   └──────────┬──────────────────┘
              │
              ▼ Test results

4. Quality Analysis
   ┌─────────────────────────────┐
   │ Calculate LOC, complexity   │
   └──────────┬──────────────────┘
              │
              ▼ Quality metrics

5. Save
   ┌─────────────────────────────┐
   │ JSON + .py files            │
   └─────────────────────────────┘
```

### Output Structure
```
results/run_20251118_143022/
├── summary.json                           # Aggregated results
├── REPORT.txt                            # Human-readable report
│
├── challenge_001_..._anthropic_*.json    # Individual metrics
├── challenge_001_..._anthropic_*.py      # Generated code
├── challenge_001_..._claude_code_*.json
├── challenge_001_..._claude_code_*.py
├── challenge_001_..._cursor_*.json
├── challenge_001_..._cursor_*.py
│
└── ... (75 pairs of .json + .py files)
```

### Result JSON Format
```json
{
  "prompt_name": "anthropic_sonnet",
  "model_name": "claude-3-5-haiku-20241022",
  "challenge_id": "challenge_001_binary_search",
  "timestamp": "2025-11-18T14:30:22.123456",

  "run_result": {
    "tokens_used": 450,
    "response_time": 1.23,
    "error": null
  },

  "evaluation": {
    "tests_passed": 9,
    "tests_failed": 0,
    "test_pass_rate": 100.0,

    "lines_of_code": 15,
    "cyclomatic_complexity": 3.5,
    "maintainability_index": 82.4,

    "execution_error": null
  }
}
```

---

## Adding New Components

### Adding a Challenge

1. **Create directory:**
   ```bash
   mkdir challenges/challenge_026_new_challenge
   ```

2. **Write description.md:**
   ```markdown
   # Challenge 026: New Challenge

   ## Task
   Implement function X that does Y.

   ## Requirements
   - Function: def my_function(input) -> output
   - Return: description
   - Complexity: O(n)
   ```

3. **Write test_solution.py:**
   ```python
   from solution import my_function

   def test_basic():
       assert my_function([1,2,3]) == expected

   # ... 10-15 tests total
   ```

4. **Add to config.yaml:**
   ```yaml
   challenges:
     - id: "challenge_026_new_challenge"
       name: "New Challenge"
       category: "algorithms"
       difficulty: "medium"
   ```

5. **Test it:**
   ```bash
   # Verify tests work with reference solution
   pytest challenges/challenge_026_new_challenge/test_solution.py -v
   ```

### Adding a Prompt

1. **Create prompt file:**
   ```bash
   cat > prompts/my_prompt.txt << 'EOF'
   You are an expert programmer.
   Write clean, efficient code.
   Always include docstrings.
   EOF
   ```

2. **Register in config.yaml:**
   ```yaml
   prompts:
     - name: "my_prompt"
       file: "prompts/my_prompt.txt"
       description: "My Custom Prompt"
   ```

3. **Run evaluation:**
   ```bash
   python main.py
   ```

---

## Aggregation Logic

After all evaluations complete, `_aggregate_results()` (lines 228-273) computes averages per prompt:

```python
for result in self.results:
    key = f"{result['prompt_name']}_{result['model_name']}"

    # Accumulate metrics
    aggregated[key]['total_challenges'] += 1
    aggregated[key]['avg_pass_rate'] += eval_data['test_pass_rate']
    aggregated[key]['avg_loc'] += eval_data['lines_of_code']
    aggregated[key]['avg_complexity'] += eval_data['cyclomatic_complexity']
    aggregated[key]['avg_tokens'] += run_data['tokens_used']
    aggregated[key]['avg_response_time'] += run_data['response_time']

# Divide by count to get averages
for key, agg in aggregated.items():
    n = agg['total_challenges']
    agg['avg_pass_rate'] /= n
    agg['avg_loc'] /= n
    # etc.
```

**Output:**
```
Prompt: anthropic_sonnet
  Average Pass Rate: 75.1%      ← PRIMARY METRIC
  Average LOC: 68.5             ← Secondary
  Average Complexity: 2.81      ← Secondary
  Average Tokens: 11,310        ← Efficiency
  Average Response Time: 12.08s ← Efficiency
```

---

## Error Handling

### API Errors
- **Network failure**: Saved as error in result, pass_rate = 0
- **Invalid key**: Clear error message, evaluation stops
- **Rate limit**: No automatic retry (user must wait)

### Test Execution Errors
- **Syntax error in generated code**: Complexity/maintainability = 0
- **Import error**: All tests fail, pass_rate = 0
- **Timeout (>10s)**: Tests marked as timeout, pass_rate = 0
- **Pytest crash**: Captured, pass_rate = 0

### Code Extraction Errors
- **No code blocks found**: Uses entire response as code
- **Multiple code blocks**: Uses first ```python``` block
- **Empty response**: Error recorded, no evaluation

---

## File Structure Reference

```
ai-agent-evaluator/
├── main.py                     # Main orchestrator
├── verify_setup.py             # Setup verification
├── create_summary_table.py     # Result visualization
│
├── config/
│   ├── config.yaml            # Configuration
│   ├── .env.example           # API key template
│   └── .env                   # Your API keys (gitignored)
│
├── runners/
│   ├── __init__.py
│   ├── base_runner.py         # Abstract base
│   ├── anthropic_runner.py    # Claude API
│   └── openai_runner.py       # GPT API
│
├── evaluators/
│   ├── __init__.py
│   └── code_evaluator.py      # Test execution & metrics
│
├── prompts/
│   ├── cursor_prompt.txt           # Cursor IDE prompt
│   ├── claude-code-system-prompt.txt  # Claude Code prompt
│   └── anthropic_prompt.txt        # Anthropic Sonnet prompt
│
├── challenges/                 # 25 challenges
│   ├── challenge_001_binary_search/
│   │   ├── description.md
│   │   ├── starter_code.py
│   │   └── test_solution.py
│   ├── challenge_002_fix_bug/
│   └── ...
│
├── experiments/               # Research experiments
│   ├── difficulty_analysis.py
│   └── DIFFICULTY_ANALYSIS_RESULTS.md
│
└── results/                   # Evaluation outputs
    └── run_YYYYMMDD_HHMMSS/
        ├── summary.json
        ├── REPORT.txt
        └── *.json, *.py files
```

---

## Performance Characteristics

### Timing
- **Single evaluation**: 1-3 seconds (API call + tests)
- **Full baseline (75 evals)**: 15-20 minutes
- **Bottleneck**: API latency (sequential calls)

### Resource Usage
- **Memory**: ~200MB (Python + dependencies)
- **Disk**: ~500KB per evaluation (JSON + code)
- **Network**: ~1-2KB per API call

### Scalability
- Current: Sequential execution
- Future: Parallel API calls (could reduce time by 5-10x)

---

## Research Focus

### What We Analyze
✅ **Test pass rate** (correctness) - primary focus
✅ Comparison across prompts
✅ Difficulty by category
✅ Which challenges are hardest

### What We Collect But Don't Deeply Analyze
📊 Lines of code (LOC)
📊 Cyclomatic complexity
📊 Maintainability index
📊 Tokens used
📊 Response time

**These secondary metrics are saved and available for future analysis, but our baseline evaluation focuses on correctness (pass rate).**

---

**For setup instructions, see SETUP.md**
**For evaluation results, see BASELINE_RESULTS.md**
