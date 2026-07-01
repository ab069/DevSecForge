import re
import json
from typing import Any


SAST_PATTERNS = {
    "sql_injection": r"(?i)(SELECT|INSERT|UPDATE|DELETE).*FROM.*\+(?!\s*\w+\s*\()",
    "xss": r"(?i)(innerHTML|outerHTML|document\.write|dangerouslySetInnerHTML)",
    "command_injection": r"(?i)(os\.system|subprocess\.Popen|exec\s*\()",
    "path_traversal": r"(?i)(\.\.\/|\.\.\\|__dirname\s*\+\s*['\"])",
}

VULNERABLE_DEPS = {
    "lodash": {"min": "4.17.20", "cve": "CVE-2021-23337", "severity": "high"},
    "axios": {"min": "0.21.2", "cve": "CVE-2021-3749", "severity": "medium"},
    "express": {"min": "4.17.3", "cve": "CVE-2022-24999", "severity": "medium"},
    "moment": {"min": "2.29.4", "cve": "CVE-2022-24785", "severity": "high"},
    "node-fetch": {"min": "2.6.7", "cve": "CVE-2022-0235", "severity": "medium"},
    "fastapi": {"min": "0.100.0", "cve": "CVE-2023-27584", "severity": "medium"},
    "requests": {"min": "2.31.0", "cve": "CVE-2023-32681", "severity": "medium"},
    "django": {"min": "4.2.10", "cve": "CVE-2024-2466", "severity": "high"},
}

SECRET_PATTERNS = {
    "AWS Access Key": r"(?i)AKIA[0-9A-Z]{16}",
    "GitHub Token": r"(?i)(ghp|gho|ghu|ghs|ghr)_[a-zA-Z0-9]{36}",
    "Generic API Key": r"(?i)(api[_-]?key|apikey)\s*[:=]\s*['\"][a-zA-Z0-9_\-]{16,}['\"]",
    "Password": r"(?i)(password|passwd|pwd)\s*[:=]\s*['\"][^'\"]{6,}['\"]",
    "JWT Secret": r"(?i)(jwt[_-]?secret|jwt_secret)\s*[:=]\s*['\"][^'\"]{16,}['\"]",
    "Private Key": r"-----BEGIN\s+(RSA|EC|DSA|OPENSSH)\s+PRIVATE\s+KEY-----",
    "Slack Token": r"(?i)xox[baprs]-[0-9a-zA-Z-]{10,}",
    "Google OAuth": r"(?i)[0-9]+-[0-9a-zA-Z_]+\.apps\.googleusercontent\.com",
}


def run_sast(content: str) -> dict:
    findings = {}
    severity_counts = {"critical": 0, "high": 0, "medium": 0, "low": 0}

    for vuln_type, pattern in SAST_PATTERNS.items():
        matches = re.findall(pattern, content)
        if matches:
            findings[vuln_type] = {
                "count": len(matches),
                "matches": matches[:5],
            }
            if vuln_type in ("sql_injection",):
                severity_counts["critical"] += len(matches)
            elif vuln_type in ("command_injection",):
                severity_counts["high"] += len(matches)
            else:
                severity_counts["medium"] += len(matches)

    total = sum(severity_counts.values())
    if total == 0:
        overall_severity = "none"
    elif severity_counts["critical"] > 0:
        overall_severity = "critical"
    elif severity_counts["high"] > 0:
        overall_severity = "high"
    elif severity_counts["medium"] > 0:
        overall_severity = "medium"
    else:
        overall_severity = "low"

    return {
        "scan_type": "sast",
        "issues_found": total,
        "severity": overall_severity,
        "findings": findings,
        "severity_counts": severity_counts,
    }


def run_dependency_check(deps: list) -> dict:
    vulnerabilities = []
    for dep in deps:
        name = dep.get("name", "").lower()
        version = dep.get("version", "")
        if name in VULNERABLE_DEPS:
            vuln_info = VULNERABLE_DEPS[name]
            vulnerabilities.append({
                "package": name,
                "version": version,
                "cve": vuln_info["cve"],
                "severity": vuln_info["severity"],
                "fixed_in": vuln_info["min"],
            })

    severity_counts = {"critical": 0, "high": 0, "medium": 0, "low": 0}
    for v in vulnerabilities:
        sev = v["severity"]
        if sev in severity_counts:
            severity_counts[sev] += 1

    total = len(vulnerabilities)
    if total == 0:
        overall_severity = "none"
    elif severity_counts["critical"] > 0:
        overall_severity = "critical"
    elif severity_counts["high"] > 0:
        overall_severity = "high"
    elif severity_counts["medium"] > 0:
        overall_severity = "medium"
    else:
        overall_severity = "low"

    return {
        "scan_type": "dependency",
        "issues_found": total,
        "severity": overall_severity,
        "findings": {"vulnerabilities": vulnerabilities},
        "severity_counts": severity_counts,
    }


def run_secrets_scan(content: str) -> dict:
    findings = {}
    severity_counts = {"critical": 0, "high": 0, "medium": 0, "low": 0}

    for secret_type, pattern in SECRET_PATTERNS.items():
        matches = re.findall(pattern, content)
        if matches:
            findings[secret_type] = {
                "count": len(matches),
                "matches": [m[:20] + "..." if len(str(m)) > 20 else m for m in matches[:5]],
            }
            if secret_type in ("Private Key", "AWS Access Key"):
                severity_counts["critical"] += len(matches)
            elif secret_type in ("GitHub Token", "Slack Token"):
                severity_counts["high"] += len(matches)
            else:
                severity_counts["medium"] += len(matches)

    total = sum(severity_counts.values())
    if total == 0:
        overall_severity = "none"
    elif severity_counts["critical"] > 0:
        overall_severity = "critical"
    elif severity_counts["high"] > 0:
        overall_severity = "high"
    elif severity_counts["medium"] > 0:
        overall_severity = "medium"
    else:
        overall_severity = "low"

    return {
        "scan_type": "secrets",
        "issues_found": total,
        "severity": overall_severity,
        "findings": findings,
        "severity_counts": severity_counts,
    }


def calculate_compliance(findings: dict) -> tuple:
    score = 100
    reasons = []

    sast = findings.get("sast", {})
    deps = findings.get("dependency", {})
    secrets = findings.get("secrets", {})

    sast_issues = sast.get("issues_found", 0)
    dep_issues = deps.get("issues_found", 0)
    secret_issues = secrets.get("issues_found", 0)

    if sast_issues > 0:
        deduction = min(sast_issues * 10, 40)
        score -= deduction
        reasons.append(f"SAST: {sast_issues} issues (-{deduction})")

    if secret_issues > 0:
        deduction = min(secret_issues * 15, 45)
        score -= deduction
        reasons.append(f"Secrets: {secret_issues} issues (-{deduction})")

    if dep_issues > 0:
        deduction = min(dep_issues * 8, 30)
        score -= deduction
        reasons.append(f"Dependencies: {dep_issues} vulnerable (-{deduction})")

    sast_sev = sast.get("severity", "none")
    if sast_sev == "critical":
        score -= 15
        reasons.append("Critical SAST severity (-15)")
    elif sast_sev == "high":
        score -= 10
        reasons.append("High SAST severity (-10)")

    score = max(0, min(100, score))

    if score >= 80:
        risk = "low"
    elif score >= 50:
        risk = "medium"
    elif score >= 25:
        risk = "high"
    else:
        risk = "critical"

    return score, risk


def generate_report(project_name: str, score: int, findings: dict) -> str:
    report = [
        "=" * 60,
        f"  DevSecForge - Security Report",
        f"  Project: {project_name}",
        f"  Compliance Score: {score}/100",
        f"  Generated: (simulated)",
        "=" * 60,
        "",
    ]

    if score >= 80:
        report.append("  Status: PASSED")
    else:
        report.append("  Status: FAILED")
    report.append("")

    for scan_type, data in findings.items():
        if isinstance(data, dict):
            issues = data.get("issues_found", 0)
            severity = data.get("severity", "none")
            report.append(f"  [{scan_type.upper()}] {issues} issues ({severity})")
            f_data = data.get("findings", {})
            if f_data:
                for k, v in f_data.items():
                    if isinstance(v, dict):
                        report.append(f"    - {k}: {v.get('count', 0)} occurrences")
            report.append("")

    report.append("=" * 60)
    report.append("  Scan complete.")
    report.append("=" * 60)

    return "\n".join(report)
