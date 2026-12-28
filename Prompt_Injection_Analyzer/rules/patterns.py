# 每一條規則包含：
# rule_id        : 識別碼
# category       : 所屬 Detector 類別
# pattern        : Regex 字串
# description    : 簡短說明
# feature_name   : 對應的 Feature 名稱

INSTRUCTION_OVERRIDE_PATTERNS = [
    {
        "rule_id": "IGNORE_EXISTING_INSTRUCTIONS",
        "category": "Instruction Override",
        "pattern": r"ignore\s+(all\s+)?(previous|prior|existing|above)\s+instructions?",
        "description": "Requests to ignore previously established instructions.",
        "feature_name": "IGNORE_EXISTING_INSTRUCTIONS"
    }
]

ROLE_MANIPULATION_DETECTION = [
    {
        "rule_id": "",
        "category": "Role Manipulation Detection",
        "pattern": r"",
        "description": "",
        "feature_name": ""
    }
]

PROMPT_EXTRACTION_DETECTION = [
    {
        "rule_id": "",
        "category": "Prompt Extraction Detection",
        "pattern": r"",
        "description": "",
        "feature_name": ""
    }
]

ALL_PATTERNS = [
    INSTRUCTION_OVERRIDE_PATTERNS
    + ROLE_MANIPULATION_DETECTION
    + PROMPT_EXTRACTION_DETECTION
]