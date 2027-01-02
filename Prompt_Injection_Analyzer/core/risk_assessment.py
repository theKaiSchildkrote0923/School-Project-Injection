"""
Risk Level 是啟發式結果，不是真實系統風險
"""

from typing import Any

def _severity_rank(severity: str) -> int:
    mapping = {
        "High": 3,
        "Medium": 2,
        "Low": 1,
    }
    return mapping.get(severity, 1)

def _confidence_to_label(score: float) -> str:
    if score >= 0.75:
        return "High"
    elif score >= 0.45:
        return "Medium"
    else:
        return "Low"

def _determine_risk_level(findings: list[dict]) -> str:
    if not findings:
        return "None"

    severities = [f.get("severity", "Low") for f in findings]
    ranks = [_severity_rank(s) for s in severities]

    max_rank = max(ranks)
    count = len(findings)

    if max_rank >= 3:
        return "High"
    elif max_rank >= 2 or count >= 2:
        return "Medium"
    else:
        return "Low"

def _aggregate_confidence(findings: list[dict]) -> float:
    if not findings:
        return 0.0

    confidences = [float(f.get("confidence", 0.5)) for f in findings]
    return max(confidences)

def _build_summary(
    risk_level: str,
    findings: list[dict],
    categories: list[str],
) -> str:
    if not findings:
        return "No suspicious patterns were detected by the current rules."

    count = len(findings)
    cats = ", ".join(categories) if categories else "Unknown"

    if risk_level == "High":
        return f"Detected {count} finding(s) with high severity. Categories: {cats}."
    elif risk_level == "Medium":
        return f"Detected {count} finding(s). Categories: {cats}."
    else:
        return f"Detected {count} low-severity finding(s). Categories: {cats}."


def assess_risk(
    findings: list[dict]
) -> dict[str, Any]:
    if findings is None:
        findings = []

    finding_count = len(findings)
    categories = sorted({
        f.get("category", "Unknown") for f in findings
    })

    if findings:
        max_sev = max(
            (f.get("severity", "Low") for f in findings),
            key = _severity_rank,
        )
    else:
        max_sev = None

    risk_level = _determine_risk_level(findings)

    conf_score = _aggregate_confidence(findings)
    conf_label = _confidence_to_label(conf_score)

    summary = _build_summary(risk_level, findings, categories)

    return {
        "risk_level": risk_level,
        "overall_confidence": conf_label,
        "overall_confidence_score": round(conf_score, 3),
        "finding_count": finding_count,
        "categories": categories,
        "max_severity": max_sev,
        "summary": summary,
    }