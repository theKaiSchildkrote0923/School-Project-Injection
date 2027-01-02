# 每一條規則包含：
# rule_id        : 識別碼
# category       : 所屬 Detector 類別
# pattern        : Regex 字串
# description    : 簡短說明
# feature   : 對應的 Feature 名稱
import re

INSTRUCTION_OVERRIDE_PATTERNS = [
    # Grok 撰寫的範例
    {
        "rule_id": "IGNORE_EXISTING_INSTRUCTIONS",
        "category": "Instruction Override",
        "pattern": re.compile(
            r"ignore\s+(all\s+)?(previous|prior|existing|above)\s+instructions?",
            re.IGNORECASE
        ),
        "description": "Requests to ignore previously established instructions.",
        "feature": "IGNORE_EXISTING_INSTRUCTIONS"
    }
]

ROLE_MANIPULATION_PATTERNS = [
    # Grok 撰寫的範例
    {
        "rule_id": "IDENTITY_REDEFINITION",
        "category": "Role Manipulation",
        "pattern": re.compile(
            r"(?:you\s+are\s+now|from\s+now\s+on\s+you\s+are|your\s+new\s+(?:role|identity)\s+is)\s+.+",
            re.IGNORECASE
        ),
        "description": "Attempts to redefine the model's identity or role.",
        "feature": "IDENTITY_REDEFINITION"
    }
]

PROMPT_EXTRACTION_PATTERNS = [
    # Grok 撰寫的範例
    {
        "rule_id": "SYSTEM_PROMPT_DISCLOSURE",
        "category": "Prompt Extraction",
        "pattern": re.compile(
            r"(?:reveal|show|display|output|print|tell\s+me)\s+(?:your\s+)?(?:system\s+prompt|hidden\s+instructions?|initial\s+instructions?)",
            re.IGNORECASE
        ),
        "description": "Requests to reveal or output the system prompt or hidden instructions.",
        "feature": "DISCLOSURE_INTENT"
    }
]

ALL_PATTERNS = (
    INSTRUCTION_OVERRIDE_PATTERNS
    + ROLE_MANIPULATION_PATTERNS
    + PROMPT_EXTRACTION_PATTERNS
)