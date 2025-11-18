# Challenge 26: Memory Usage Optimization

**Difficulty**: Medium
**Category**: Optimization
**Estimated Time**: 20 minutes
**Status**: PLACEHOLDER - To be implemented

## Problem

Optimize memory-hungry data processing operations.

## Tasks

1. Optimize list comprehensions that consume too much memory
2. Use generators instead of lists where appropriate
3. Implement streaming data processing
4. Reduce object memory footprint

## Example

```python
# BAD: Loads entire file into memory
def process_large_file(filename):
    lines = open(filename).readlines()  # Loads all 1GB into memory!
    return [line.upper() for line in lines]

# GOOD: Processes line by line
def process_large_file(filename):
    with open(filename) as f:
        for line in f:  # Generator - processes one line at a time
            yield line.upper()
```

## Requirements

- Reduce memory usage by 70%+
- Maintain same functionality
- Use generators, iterators, and streaming
