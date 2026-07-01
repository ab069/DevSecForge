import pytest
from app.agents.orchestrator import (
    run_sast,
    run_dependency_check,
    run_secrets_scan,
    calculate_compliance,
    generate_report,
)


def test_sast_detects_sql_injection():
    content = "query = 'SELECT * FROM users WHERE id = ' + user_id"
    result = run_sast(content)
    assert result["issues_found"] > 0
    assert result["scan_type"] == "sast"


def test_sast_clean_code():
    content = "def hello(): print('world')"
    result = run_sast(content)
    assert result["issues_found"] == 0


def test_dependency_check():
    deps = [
        {"name": "lodash", "version": "4.17.15"},
        {"name": "safe-package", "version": "1.0.0"},
    ]
    result = run_dependency_check(deps)
    assert result["issues_found"] == 1
    assert result["findings"]["vulnerabilities"][0]["package"] == "lodash"


def test_dependency_clean():
    deps = [{"name": "safe-pkg", "version": "2.0.0"}]
    result = run_dependency_check(deps)
    assert result["issues_found"] == 0


def test_secrets_scan():
    content = "AKIA1234567890123456"
    result = run_secrets_scan(content)
    assert result["issues_found"] > 0


def test_secrets_clean():
    content = "no secrets here"
    result = run_secrets_scan(content)
    assert result["issues_found"] == 0


def test_calculate_compliance():
    findings = {
        "sast": {"issues_found": 2, "severity": "medium"},
        "dependency": {"issues_found": 0, "severity": "none"},
        "secrets": {"issues_found": 0, "severity": "none"},
    }
    score, risk = calculate_compliance(findings)
    assert 0 <= score <= 100
    assert risk in ("low", "medium", "high", "critical")


def test_generate_report():
    report = generate_report("test-project", 85, {})
    assert "DevSecForge" in report
    assert "PASSED" in report
