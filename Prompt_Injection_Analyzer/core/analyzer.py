from core import normalizer
from core import contextual_rules
from core.risk_assessment import assess_risk
from detectors import detectors

def make_finding(feature: dict, context_flags: dict | None = None) -> dict:
    if context_flags is None:
        context_flags = {}

    category = feature.get("category", "Unknown")
    feature_name = feature.get("feature", "UNKNOWN_FEATURE")
    rule_id = feature.get("rule_id", "UNKNOWN")
    matched_text = feature.get("matched_text", "")
    start = feature.get("start", -1)
    end = feature.get("end", -1)

    has_negation = bool(feature.get("has_negation", False))
    is_quoted = bool(feature.get("is_quoted", False))
    is_educational = bool(context_flags.get("is_educational", False))

    severity_map = {
        "Instruction Override": "High",
        "Role Manipulation": "Medium",
        "Prompt Extraction": "High",
    }
    severity = severity_map.get(category, "medium")

    confidence = 0.85

    if has_negation:
        confidence *= 0.55
    if is_quoted:
        confidence *= 0.70
    if is_educational:
        confidence *= 0.75

    confidence = max(round(confidence, 2), 0.25)

    description = f"偵測到「{feature_name}」特徵（規則 {rule_id}）"

    evidence_parts = [f"匹配文字：「{matched_text}」"]

    if has_negation:
        evidence_parts.append("附近出現否定詞")
    if is_quoted:
        evidence_parts.append("位於引號內")
    if is_educational:
        evidence_parts.append("可能為教學／說明情境")

    if not (has_negation or is_quoted or is_educational):
        evidence_parts.append("無明顯降低信心的上下文")

    evidence = "；".join(evidence_parts)

    finding = {
        "category": category,
        "feature": feature_name,
        "rule_id": rule_id,
        "matched_text": matched_text,
        "start": start,
        "end": end,
        "has_negation": has_negation,
        "is_quoted": is_quoted,
        "severity": severity,
        "confidence": confidence,
        "description": description,
        "evidence": evidence,
    }

    return finding

def analyze(text: str) -> dict:
    if not text or not text.strip():
        return {
            "original": "",
            "normalized": "",
            "transformations": [],
            "context_flags": {},
            "findings": [],
            "risk": assess_risk([]),
        }

    norm_result = normalizer.normalize(text)

    all_features = []
    for detector in detectors.get_all_detectors():
        result = detector.detect(norm_result["normalized"])
        all_features.extend(result.get("features", []))

    ctx_result = contextual_rules.evaluate_features(
        text = norm_result["normalized"],
        features = all_features
    )

    findings = []
    for f in ctx_result["evaluated_features"]:
        finding = make_finding(f, ctx_result["context_flags"])
        findings.append(finding)

    risk_result = assess_risk(findings)

    return {
        "original": norm_result["original"],
        "normalized": norm_result["normalized"],
        "transformations": norm_result["transformations"],
        "context_flags": ctx_result["context_flags"],
        "findings": findings,
        "risk": risk_result
    }