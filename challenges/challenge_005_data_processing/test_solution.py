import pytest
from solution import LogAnalyzer, LogEntry, LogStats

def test_parse_valid_log():
    analyzer = LogAnalyzer()
    line = "2024-01-01 10:00:00 INFO User login user_id=123"
    entry = analyzer.parse_log_line(line)

    assert entry is not None
    assert entry.level == "INFO"
    assert entry.user_id == 123

def test_parse_log_without_user():
    analyzer = LogAnalyzer()
    line = "2024-01-01 10:00:00 ERROR Database error"
    entry = analyzer.parse_log_line(line)

    assert entry is not None
    assert entry.level == "ERROR"
    assert entry.user_id is None

def test_parse_malformed_log():
    analyzer = LogAnalyzer()
    line = "This is not a valid log line"
    entry = analyzer.parse_log_line(line)

    assert entry is None

def test_analyze_logs_basic():
    analyzer = LogAnalyzer()
    logs = [
        "2024-01-01 10:00:00 INFO Login user_id=1",
        "2024-01-01 10:01:00 ERROR Failed user_id=2",
        "2024-01-01 10:02:00 INFO Logout user_id=1",
    ]

    stats = analyzer.analyze_logs(logs)
    assert stats.total_logs == 3
    assert stats.logs_by_level["INFO"] == 2
    assert stats.logs_by_level["ERROR"] == 1
    assert stats.logs_by_user[1] == 2
    assert stats.logs_by_user[2] == 1

def test_analyze_logs_error_rate():
    analyzer = LogAnalyzer()
    logs = [
        "2024-01-01 10:00:00 INFO Login user_id=1",
        "2024-01-01 10:01:00 ERROR Failed user_id=2",
        "2024-01-01 10:02:00 ERROR Failed user_id=3",
        "2024-01-01 10:03:00 INFO Logout user_id=1",
    ]

    stats = analyzer.analyze_logs(logs)
    assert stats.error_rate == 0.5  # 2 errors out of 4

def test_analyze_logs_most_active_user():
    analyzer = LogAnalyzer()
    logs = [
        "2024-01-01 10:00:00 INFO Login user_id=1",
        "2024-01-01 10:01:00 INFO Action user_id=1",
        "2024-01-01 10:02:00 INFO Logout user_id=1",
        "2024-01-01 10:03:00 INFO Login user_id=2",
    ]

    stats = analyzer.analyze_logs(logs)
    assert stats.most_active_user == 1

def test_analyze_logs_with_malformed():
    analyzer = LogAnalyzer()
    logs = [
        "2024-01-01 10:00:00 INFO Login user_id=1",
        "This is garbage",
        "2024-01-01 10:02:00 ERROR Failed user_id=2",
    ]

    stats = analyzer.analyze_logs(logs)
    assert stats.total_logs == 2  # Only valid logs counted

def test_detect_anomalies():
    analyzer = LogAnalyzer()
    logs_by_user = {
        1: 5,
        2: 5,
        3: 50,  # Anomaly: 10x more than others
        4: 5,
    }

    anomalies = analyzer.detect_anomalies(logs_by_user)
    assert len(anomalies) > 0
    assert any("3" in anomaly for anomaly in anomalies)

def test_generate_report():
    analyzer = LogAnalyzer()
    stats = LogStats(
        total_logs=100,
        logs_by_level={"INFO": 80, "ERROR": 20},
        logs_by_user={1: 50, 2: 50},
        error_rate=0.2,
        most_active_user=1,
        anomalies=[]
    )

    report = analyzer.generate_report(stats)
    assert "100" in report
    assert "INFO" in report
    assert "0.2" in report or "20%" in report
