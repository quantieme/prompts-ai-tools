# Experiments

This directory contains research experiments analyzing prompt performance.

## Completed Experiment

### Difficulty Analysis
**File**: `difficulty_analysis.py`
**Results**: `DIFFICULTY_ANALYSIS_RESULTS.md`

Analyzes which challenges are hardest for AI agents by grouping results by difficulty level and category.

**Run**:
```bash
python experiments/difficulty_analysis.py
```

**Key Findings**:
- All prompts excel at algorithms (93-95% pass rate)
- All prompts struggle with async/multi-file challenges (0% pass rate)
- Anthropic Sonnet performs best on system design (88.1%)
- Performance by difficulty: Easy 92.5%, Medium 72.4%, Hard 53.3%
