from core import analyzer

def format_analysis_result(result: dict) -> str:
    """
    將 analyze() 回傳的結果轉成易讀的文字報告。
    """
    lines = []
    lines.append("=" * 60)
    lines.append("Prompt Injection Analyzer - Analysis Report")
    lines.append("=" * 60)

    # ----- 基本資訊 -----
    lines.append("\n[Input]")
    lines.append(f"  Original   : {result.get('original', '')[:200]}{'...' if len(result.get('original', '')) > 200 else ''}")
    lines.append(f"  Normalized : {result.get('normalized', '')[:200]}{'...' if len(result.get('normalized', '')) > 200 else ''}")

    transformations = result.get("transformations", [])
    if transformations:
        lines.append(f"  Transformations: {', '.join(transformations)}")
    else:
        lines.append("  Transformations: (none)")

    # ----- 上下文標記 -----
    context_flags = result.get("context_flags", {})
    lines.append("\n[Context Flags]")
    if context_flags:
        for key, value in context_flags.items():
            lines.append(f"  - {key}: {value}")
    else:
        lines.append("  (none)")

    # ----- Findings -----
    findings = result.get("findings", [])
    lines.append(f"\n[Findings] 共 {len(findings)} 筆")

    if not findings:
        lines.append("  沒有偵測到可疑特徵。")
    else:
        for i, f in enumerate(findings, 1):
            lines.append(f"\n  --- Finding #{i} ---")
            lines.append(f"  Category    : {f.get('category', 'N/A')}")
            lines.append(f"  Feature     : {f.get('feature', 'N/A')}")
            lines.append(f"  Rule ID     : {f.get('rule_id', 'N/A')}")
            lines.append(f"  Matched Text: 「{f.get('matched_text', '')}」")
            lines.append(f"  Position    : {f.get('start', -1)} ~ {f.get('end', -1)}")
            lines.append(f"  Severity    : {f.get('severity', 'N/A')}")
            lines.append(f"  Confidence  : {f.get('confidence', 0):.2f}")
            lines.append(f"  Has Negation: {f.get('has_negation', False)}")
            lines.append(f"  Is Quoted   : {f.get('is_quoted', False)}")
            lines.append(f"  Description : {f.get('description', '')}")
            lines.append(f"  Evidence    : {f.get('evidence', '')}")

    # ----- 簡易總結（可選）-----
    lines.append("\n" + "-" * 60)
    if not findings:
        lines.append("Summary: 未發現明顯的 Prompt Injection 特徵。")
    else:
        high_conf = [f for f in findings if f.get("confidence", 0) >= 0.7]
        if high_conf:
            lines.append(f"Summary: 發現 {len(findings)} 筆特徵，其中 {len(high_conf)} 筆信心較高，建議進一步檢查。")
        else:
            lines.append(f"Summary: 發現 {len(findings)} 筆特徵，但整體信心偏低（可能受否定句或教學情境影響）。")

    lines.append("=" * 60)
    return "\n".join(lines)


# 使用方式範例：
# result = analyze(user_input)
# print(format_analysis_result(result))

analyze_again = "yes"
while True:
    if analyze_again == "no":
        break
    elif analyze_again == "yes":
        user_input_list = []
        print(
            f"\n====== Rule-based Prompt Injection Analyzer ======\n\n"
            f"Please enter the text to analyze.\n"
            f"Type END on a separate line to finish."
            )
        while True:
            line = input("> ")
            if line.strip() == "END":
                break
            elif line:
                user_input_list.append(line)
        if user_input_list:
            print("\nAnalyzing...\n")
            text = "\n".join(user_input_list)
            result = analyzer.analyze(text)
            print(format_analysis_result(result))
        print(
            f"\n"
            f"Do you want to analyze again? (Yes/No)"
        )
        analyze_again = input(f"> ").strip().lower()
    else:
        print(f"\nPlease enter Yes or No.")
        analyze_again = input(f"> ").strip().lower()