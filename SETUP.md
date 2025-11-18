# Setup Guide

Complete setup instructions for running the AI Agent Evaluator.

---

## Prerequisites

- **Python 3.8+**
- **pip** package manager
- **Git** (for cloning)
- **API Key**: Anthropic API key (required)

---

## Step 1: Clone or Download the Project

```bash
# If cloning from GitHub
git clone https://github.com/yourusername/ai-agent-evaluator.git
cd ai-agent-evaluator

# Or if you downloaded a ZIP
cd ai-agent-evaluator
```

---

## Step 2: Install Python Dependencies

Choose one of these options:

### Option A: Latest Versions (Quick Start)
```bash
pip install -r requirements.txt
```

### Option B: Pinned Versions (Exact Reproducibility)
```bash
pip install -r requirements-pinned.txt
```

**What gets installed:**
- `anthropic` - Anthropic API client
- `openai` - OpenAI API client (optional)
- `pytest` - Test runner
- `radon` - Code quality metrics
- `python-dotenv` - Environment variables
- `pandas` - Data analysis
- `pyyaml` - Configuration files

---

## Step 3: Get Your API Key

### Anthropic API Key (Required)

1. **Sign up**: Go to https://console.anthropic.com/
2. **Navigate to API Keys**: https://console.anthropic.com/settings/keys
3. **Create Key**: Click "Create Key", name it "ai-evaluator"
4. **Copy Key**: Save it immediately (format: `sk-ant-api03-...`)

**Pricing**: New accounts get $5 free credit. Full evaluation costs ~$2-3.

### OpenAI API Key (Optional)

Only needed if testing GPT models:
1. Sign up: https://platform.openai.com/
2. Navigate to: https://platform.openai.com/api-keys
3. Create key, copy it (format: `sk-proj-...`)

---

## Step 4: Configure API Keys

```bash
# Copy the example configuration file
cp config/.env.example config/.env

# Edit the file with your keys
nano config/.env  # or use any text editor
```

**Add your keys to `config/.env`:**
```bash
# Required
ANTHROPIC_API_KEY=sk-ant-api03-YOUR_ACTUAL_KEY_HERE

# Optional (only for GPT testing)
OPENAI_API_KEY=sk-proj-YOUR_ACTUAL_KEY_HERE
```

**Important:** Never commit `.env` to git - it's already in `.gitignore`.

---

## Step 5: Verify Setup

Run the verification script to check everything is configured correctly:

```bash
python verify_setup.py
```

**Expected output:**
```
✅ Prompts directory
✅ Challenges directory
✅ Config directory
✅ ANTHROPIC_API_KEY is set
✅ anthropic installed
✅ pytest installed
...
✅ ALL CHECKS PASSED! You're ready to run the evaluation.
```

If you see any ❌ errors, fix them before continuing.

---

## Step 6: Run Your First Evaluation

### Quick Test (3 challenges, ~1 minute)

For a quick test, edit `config/config.yaml` and comment out all but 3 challenges:

```yaml
challenges:
  - id: "challenge_001_binary_search"
    name: "Binary Search Implementation"
    category: "basic"
    difficulty: "easy"

  - id: "challenge_002_fix_bug"
    name: "Debug Shopping Cart"
    category: "debugging"
    difficulty: "easy"

  - id: "challenge_003_refactor"
    name: "Refactor Authentication"
    category: "refactoring"
    difficulty: "medium"

  # Comment out the rest...
```

Then run:
```bash
python main.py
```

### Full Evaluation (25 challenges, ~15-20 minutes)

With default `config/config.yaml`:
```bash
python main.py
```

**What happens:**
- Tests 3 prompts × 25 challenges = 75 evaluations
- Each evaluation: AI generates code → Tests run → Metrics calculated
- Results saved to `results/run_YYYYMMDD_HHMMSS/`

---

## Step 7: View Results

### View Summary Report
```bash
# Find your latest results
ls -lt results/

# View the report
cat results/run_*/REPORT.txt
```

### Generate Summary Table
```bash
python create_summary_table.py results/run_YYYYMMDD_HHMMSS
```

### Examine Individual Results
```bash
# View generated code
cat results/run_*/challenge_001_binary_search_anthropic_sonnet_*.py

# View JSON metrics
cat results/run_*/challenge_001_binary_search_anthropic_sonnet_*.json
```

---

## Troubleshooting

### Error: "ANTHROPIC_API_KEY is NOT set"

**Fix:**
```bash
# Check if .env exists
ls -la config/.env

# If missing, create it
cp config/.env.example config/.env
nano config/.env  # Add your key
```

### Error: "ModuleNotFoundError: No module named 'X'"

**Fix:**
```bash
pip install -r requirements.txt
```

### Error: "Invalid API key"

**Possible causes:**
- Key copied incorrectly (check for extra spaces)
- Key was revoked
- Wrong key format

**Fix:**
- Generate a new key from the dashboard
- Copy carefully, no extra whitespace
- Verify format starts with `sk-ant-api03-` or `sk-proj-`

### Error: "Rate limit exceeded"

**Fix:** Wait 60 seconds and retry. Anthropic free tier has rate limits.

### Tests are failing but code looks correct

**Possible causes:**
- AI generated extra text outside code blocks
- Test is too strict
- Model hallucinated incorrect solution

**Debug:**
```bash
# Check the generated code
cat results/run_*/challenge_XXX_*.py

# Run tests manually
pytest challenges/challenge_XXX/test_solution.py -v
```

---

## Configuration

### Changing Which Prompts to Test

Edit `config/config.yaml`:
```yaml
prompts:
  - name: "anthropic_sonnet"  # Keep this
    file: "prompts/anthropic_prompt.txt"
    description: "Anthropic Sonnet 4.5 Prompt"

  # - name: "cursor_agent"  # Comment out to skip
  #   file: "prompts/cursor_prompt.txt"
  #   description: "Cursor IDE Agent Prompt v2.0"
```

### Changing Which Model to Use

Edit `config/config.yaml`:
```yaml
models:
  anthropic:
    - name: "claude-3-haiku"
      api_name: "claude-3-5-haiku-20241022"  # Current model
    # Add more models here
```

### Adding Your Own Prompt

1. Create `prompts/my_prompt.txt` with your system prompt
2. Add to `config/config.yaml`:
   ```yaml
   prompts:
     - name: "my_prompt"
       file: "prompts/my_prompt.txt"
       description: "My Custom Prompt"
   ```
3. Run: `python main.py`

---

## Next Steps

Once setup is complete:

1. **Understand the system**: Read `DESIGN.md`
2. **Review baseline results**: Read `RESULTS.md`
3. **Run experiments**: See `experiments/` directory
4. **Add challenges**: See `DESIGN.md` for instructions

---

## System Requirements

- **Disk Space**: ~500MB (for dependencies + results)
- **Memory**: ~2GB RAM
- **Network**: Stable internet for API calls
- **OS**: Linux, macOS, or Windows (with Python)

---

## Security Best Practices

✅ **DO:**
- Keep `.env` file private
- Use separate keys for testing
- Set usage limits in API dashboard
- Rotate keys periodically

❌ **DON'T:**
- Commit `.env` to git
- Share API keys publicly
- Use production keys for experiments
- Store keys in code files

---

**You're all set! Run `python main.py` to start evaluating prompts.**
