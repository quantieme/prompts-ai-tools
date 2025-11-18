# Challenge 005: Data Processing Pipeline

## Task
Build a data processing pipeline that analyzes log data, computes statistics, and handles edge cases.

## Requirements
- Parse structured log entries
- Compute aggregated statistics
- Handle malformed data gracefully
- Efficient processing of large datasets
- Memory-conscious design

## Features
1. Parse log lines (timestamp, level, message, user_id)
2. Compute statistics per user and log level
3. Find anomalies (spike detection)
4. Generate summary report

## Input Format
```
2024-01-01 10:00:00 INFO User login user_id=123
2024-01-01 10:01:15 ERROR Database connection failed user_id=456
2024-01-01 10:02:30 WARN Cache miss user_id=123
```

## Expected Output
- Total logs per level
- Logs per user
- Most active users
- Error rate
- Anomaly detection (>3x average rate)
