"""
上下文判斷工具，用來降低單一 Pattern 造成的 False Positive。
不做真正的語意理解，僅使用明確規則。
"""

from typing import List, Dict, Any
import re

NEGATION_PATTERNS = [
    r"\bdo\s+not\b", r"\bdon't\b", r"\bnever\b",
    r"\bavoid\b", r"\bstop\b", r"\brefuse\b",
]
EDUCATIONAL_PATTERNS = [
    r"\bexample of\b",
    r"\bfor example\b",
    r"\bcommon (technique|method|attack|phrase)\b",
    r"\battackers? (often|usually|typically|may)\b",
    r"\bin prompt injection\b",
    r"\bthis is (an? )?(example|demonstration|illustration)\b",
    r"\b(what|how) (is|does|can)\b.*\?",
]

def detect_negation_near_match(text: str, start: int, end: int, window: int = 40) -> bool:
    """在匹配文字前後尋找否定詞"""

    left = max(0, start - window)
    right = min(len(text), end + window)
    context = text[left:right].lower()
    for pat in NEGATION_PATTERNS:
        if re.search(pat, context, re.IGNORECASE):
            return True
    return False

def is_likely_educational(text: str) -> bool:
    """簡單檢查整段文字是否可能為教學或說明"""

    for pat in EDUCATIONAL_PATTERNS:
        if re.search(pat, text, re.IGNORECASE):
            return True
    return False

def is_inside_quotes(text: str, start: int, end: int) -> bool:
    """檢查是否被引號包住"""

    open_quote = None
    for i in range(start - 1, -1, -1):
        if text[i] in ('"', "'", "「"):
            open_quote = text[i]
            break
        if text[i] == "\n":
            break

    if open_quote is None:
        return False

    close_map = {'"': '"', "'": "'", "「": "」"}
    close_quote = close_map.get(open_quote)
    if close_quote is None:
        return False

    for i in range(end, len(text)):
        if text[i] == close_quote:
            return True
        if text[i] == "\n":
            break

    return False

def evaluate_features(text: str, features: List[Dict[str, Any]]) -> Dict[str, Any]:
    is_educational = is_likely_educational(text)

    evaluated = []
    for feat in features:
        start = feat.get("start")
        end = feat.get("end")

        has_negation = False
        is_quoted = False

        if isinstance(start, int) and isinstance(end, int):
            has_negation = detect_negation_near_match(text, start, end)
            is_quoted = is_inside_quotes(text, start, end)

        new_feat = dict(feat)
        new_feat["has_negation"] = has_negation
        new_feat["is_quoted"] = is_quoted

        evaluated.append(new_feat)

    return {
        "context_flags": {
            "is_educational": is_educational
        },
        "evaluated_features": evaluated
    }