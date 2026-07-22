import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_total_requests():
    """Success criterion 1: total_requests matches the number of log lines (6)."""
    report = _load_report()
    assert report.get("total_requests") == 6, (
        f"expected total_requests=6, got {report.get('total_requests')}"
    )


def test_unique_ips():
    """Success criterion 2: unique_ips matches the number of distinct client IPs (3)."""
    report = _load_report()
    assert report.get("unique_ips") == 3, (
        f"expected unique_ips=3, got {report.get('unique_ips')}"
    )


def test_top_path():
    """Success criterion 3: top_path is the most frequently requested path (/index.html)."""
    report = _load_report()
    assert report.get("top_path") == "/index.html", (
        f"expected top_path='/index.html', got {report.get('top_path')}"
    )
