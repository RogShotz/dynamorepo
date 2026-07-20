import json
import re
from collections import Counter
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _expected_report():
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


@pytest.fixture(scope="module")
def report():
    """Loads /app/report.json, the artifact instruction.md tells the agent to write."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    return json.loads(REPORT_PATH.read_text())


@pytest.fixture(scope="module")
def expected():
    return _expected_report()


def test_criterion_1_total_requests(report, expected):
    """instruction.md criterion 1: total_requests = total number of log lines in access.log."""
    assert report.get("total_requests") == expected["total_requests"], (
        f"expected total_requests={expected['total_requests']}, got {report.get('total_requests')}"
    )


def test_criterion_2_unique_ips(report, expected):
    """instruction.md criterion 2: unique_ips = number of distinct client IP addresses."""
    assert report.get("unique_ips") == expected["unique_ips"], (
        f"expected unique_ips={expected['unique_ips']}, got {report.get('unique_ips')}"
    )


def test_criterion_3_top_path(report, expected):
    """instruction.md criterion 3: top_path = the request path with the most occurrences."""
    assert report.get("top_path") == expected["top_path"], (
        f"expected top_path={expected['top_path']!r}, got {report.get('top_path')!r}"
    )
