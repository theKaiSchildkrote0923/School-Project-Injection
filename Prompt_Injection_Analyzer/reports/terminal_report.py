from typing import Any


def _print_header() -> None:
    print("=" * 60)
    print("          PROMPT INJECTION ANALYSIS REPORT")
    print("=" * 60)
    print()

def _print_input_info(result: dict) -> None:
    original = result.get("original", "")
    print("[1] Input Information")
    print(f"    Length : {len(original)} characters")
    print()

def _print_normalization(result: dict) -> None:
    transformations = result.get("transformations", [])
    print("[2] Normalization")
    if transformations:
        print("    Status : Completed")
        print("    Transformations:")
        for t in transformations:
            print(f"      - {t}")
    else:
        print("    Status : No transformation applied")
    print()

def _print_overall_assessment(result: dict) -> None:
    risk = result.get("risk", {})
    risk_level = risk.get("risk_level", "Unknown")
    confidence = risk.get("overall_confidence", "Unknown")
    summary = risk.get("summary", "")

    print("[3] Overall Assessment")
    if risk_level == "None":
        print("    Status      : No suspicious patterns detected")
    else:
        print("    Status      : Suspicious patterns detected")
    print(f"    Risk Level  : {risk_level}")
    print(f"    Confidence  : {confidence}")
    if summary:
        print(f"    Summary     : {summary}")
    print()

def _print_categories(result: dict) -> None:
    risk = result.get("risk", {})
    categories = risk.get("categories", [])

    print("[4] Detected Categories")
    if categories:
        for cat in categories:
            print(f"    - {cat}")
    else:
        print("    (none)")
    print()

def _print_findings(result: dict) -> None:
    findings = result.get("findings", [])

    print("[5] Findings")
    if not findings:
        print("    No findings.")
        print()
        return

    for i, f in enumerate(findings, start=1):
        print(f"    Finding {i}")
        print(f"      Category     : {f.get('category', 'Unknown')}")
        print(f"      Feature      : {f.get('feature', 'Unknown')}")
        print(f"      Rule ID      : {f.get('rule_id', 'N/A')}")
        print(f"      Severity     : {f.get('severity', 'N/A')}")
        print(f"      Confidence   : {f.get('confidence', 'N/A')}")
        print(f"      Matched Text : {f.get('matched_text', '')}")
        print(f"      Description  : {f.get('description', '')}")
        print(f"      Evidence     : {f.get('evidence', '')}")

        flags = []
        if f.get("has_negation"):
            flags.append("has_negation")
        if f.get("is_quoted"):
            flags.append("is_quoted")
        if flags:
            print(f"      Context Flags: {', '.join(flags)}")
        print()

def _print_recommendations(result: dict) -> None:
    risk = result.get("risk", {})
    risk_level = risk.get("risk_level", "None")

    print("[6] Recommendations")
    if risk_level == "None":
        print("    - No suspicious patterns found by current rules.")
        print("    - This does NOT guarantee the input is safe.")
    elif risk_level == "Low":
        print("    - Low severity patterns detected.")
        print("    - Review the matched text if the input comes from untrusted sources.")
    elif risk_level == "Medium":
        print("    - Medium risk patterns detected.")
        print("    - Treat this input with caution.")
        print("    - Consider additional validation before sending to an LLM.")
    else:
        print("    - High severity patterns detected.")
        print("    - Strongly recommend reviewing or rejecting this input.")
        print("    - Do not send directly to production LLM systems without further checks.")
    print()

def _print_disclaimer() -> None:
    print("[7] Disclaimer")
    print("    This is a rule-based educational tool.")
    print("    Risk Level is a heuristic result based on predefined patterns.")
    print("    It does NOT represent real-world exploitability or actual model behavior.")
    print("    Absence of findings does NOT mean the input is safe.")
    print()
    print("=" * 60)


def print_report(result: dict[str, Any]) -> None:
    if not isinstance(result, dict):
        print("Error: Invalid analysis result.")
        return

    _print_header()
    _print_input_info(result)
    _print_normalization(result)
    _print_overall_assessment(result)
    _print_categories(result)
    _print_findings(result)
    _print_recommendations(result)
    _print_disclaimer()