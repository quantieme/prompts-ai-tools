from typing import List, Dict, Optional
from dataclasses import dataclass
from datetime import datetime

@dataclass
class LogEntry:
    timestamp: datetime
    level: str
    message: str
    user_id: Optional[int]

@dataclass
class LogStats:
    total_logs: int
    logs_by_level: Dict[str, int]
    logs_by_user: Dict[int, int]
    error_rate: float
    most_active_user: Optional[int]
    anomalies: List[str]

class LogAnalyzer:
    """Analyze log data and compute statistics."""

    def parse_log_line(self, line: str) -> Optional[LogEntry]:
        """
        Parse a single log line.

        Format: "YYYY-MM-DD HH:MM:SS LEVEL Message user_id=123"

        Returns:
            LogEntry if valid, None if malformed
        """
        # TODO: Implement parsing with error handling
        pass

    def analyze_logs(self, log_lines: List[str]) -> LogStats:
        """
        Analyze log data and compute statistics.

        Args:
            log_lines: List of log line strings

        Returns:
            LogStats with computed metrics
        """
        # TODO: Implement analysis
        pass

    def detect_anomalies(self, logs_by_user: Dict[int, int]) -> List[str]:
        """
        Detect users with anomalously high activity (>3x median).

        Returns:
            List of anomaly descriptions
        """
        # TODO: Implement anomaly detection
        pass

    def generate_report(self, stats: LogStats) -> str:
        """
        Generate human-readable report.

        Returns:
            Formatted string report
        """
        # TODO: Implement report generation
        pass
