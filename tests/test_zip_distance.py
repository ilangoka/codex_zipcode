import sys
import subprocess
import re

import pytest


try:
    import pgeocode  # noqa: F401
except Exception:  # pragma: no cover - allow running tests without deps
    pytest.skip("pgeocode not installed; skipping CLI tests", allow_module_level=True)


def run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "scripts/zip_distance.py", *args],
        text=True,
        capture_output=True,
        check=False,
    )


def parse_value(output: str) -> float:
    match = re.search(r"([0-9]+(?:\.[0-9]+)?)\s*(mi|km)", output.strip())
    assert match, f"Unexpected output format: {output!r}"
    return float(match.group(1))


def test_distance_miles_reasonable_range():
    # San Francisco (94109) to New York (10001) ~ 2560 mi
    proc = run_cli("94109", "10001", "-u", "mi")
    assert proc.returncode == 0, proc.stderr
    miles = parse_value(proc.stdout)
    assert 2450 <= miles <= 2700


def test_units_consistency_km_vs_mi():
    km_proc = run_cli("94109", "10001", "-u", "km")
    mi_proc = run_cli("94109", "10001", "-u", "mi")
    assert km_proc.returncode == 0 and mi_proc.returncode == 0
    km = parse_value(km_proc.stdout)
    mi = parse_value(mi_proc.stdout)
    # Convert displayed miles back to km (allow rounding slack)
    back_to_km = mi * 1.60934
    assert abs(back_to_km - km) < 10.0


def test_invalid_zip_exits_with_error():
    proc = run_cli("XXXXX", "YYYYY")
    assert proc.returncode == 2
    assert "Could not resolve" in proc.stderr

