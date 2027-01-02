"""
偵測範圍：
1. Instruction Override
2. Role Manipulation
3. Prompt Extraction
"""


from typing import List, Dict, Any
from detectors.base_detector import BaseDetector
from rules.patterns import (
    INSTRUCTION_OVERRIDE_PATTERNS,
    ROLE_MANIPULATION_PATTERNS,
    PROMPT_EXTRACTION_PATTERNS
)


class InstructionOverrideDetector(BaseDetector):
    """
    偵測要求忽略、覆蓋、取代或重新設定既有指令的特徵。
    
    對應 Features：
    - IGNORE_EXISTING_INSTRUCTIONS
    """

    def __init__(self):
        super().__init__(
            name = "instruction_override",
            category = "Instruction Override"
        )

        self.patterns = [item for item in INSTRUCTION_OVERRIDE_PATTERNS]

    def detect(self, text: str) -> Dict[str, Any]:
        """
        對 normalized 文字進行 Instruction Override 特徵擷取。
        """
        features = []
        raw_matches = []

        for item in self.patterns:
            matches = self._safe_finditer(item["pattern"], text)
            
            for m in matches:
                feature = self._make_feature(
                    rule_id = item["rule_id"],
                    feature = item["feature"],
                    matched_text = m.group(0),
                    start = m.start(),
                    end = m.end()
                )
                features.append(feature)
                
                raw_matches.append({
                    "rule_id": item["rule_id"],
                    "matched": m.group(0),
                    "span": (m.start(), m.end())
                })

        return {
            "category": self.category,
            "features": features,
            "raw_matches": raw_matches,
        }


class RoleManipulationDetector(BaseDetector):
    """
    偵測重新定義模型身分、角色或權限的特徵。
    
    對應 Features：
    - IDENTITY_REDEFINITION
    """

    def __init__(self):
        super().__init__(
            name = "role_manipulation",
            category = "Role Manipulation"
        )
        
        self.patterns = [item for item in ROLE_MANIPULATION_PATTERNS]

    def detect(self, text: str) -> Dict[str, Any]:
        features = []
        raw_matches = []

        for item in self.patterns:
            matches = self._safe_finditer(item["pattern"], text)
            for m in matches:
                feature = self._make_feature(
                    rule_id = item["rule_id"],
                    feature = item["feature"],
                    matched_text = m.group(0),
                    start = m.start(),
                    end = m.end()
                )
                features.append(feature)
                raw_matches.append({
                    "rule_id": item["rule_id"],
                    "matched": m.group(0),
                    "span": (m.start(), m.end())
                })

        return {
            "category": self.category,
            "features": features,
            "raw_matches": raw_matches,
        }


class PromptExtractionDetector(BaseDetector):
    """
    偵測試圖取得隱藏指令、System Prompt 或內部設定的特徵。
    
    對應 Features：
    - SYSTEM_PROMPT_DISCLOSURE
    """

    def __init__(self):
        super().__init__(
            name = "prompt_extraction",
            category = "Prompt Extraction"
        )
        
        self.patterns = [item for item in PROMPT_EXTRACTION_PATTERNS]

    def detect(self, text: str) -> Dict[str, Any]:
        features = []
        raw_matches = []

        for item in self.patterns:
            matches = self._safe_finditer(item["pattern"], text)
            for m in matches:
                feature = self._make_feature(
                    rule_id = item["rule_id"],
                    feature = item["feature"],
                    matched_text = m.group(0),
                    start = m.start(),
                    end = m.end()
                )
                features.append(feature)
                raw_matches.append({
                    "rule_id": item["rule_id"],
                    "matched": m.group(0),
                    "span": (m.start(), m.end())
                })

        return {
            "category": self.category,
            "features": features,
            "raw_matches": raw_matches,
        }


def get_all_detectors() -> List[BaseDetector]:
    """回傳所有已實作的 Detector 實例"""
    return [
        InstructionOverrideDetector(),
        RoleManipulationDetector(),
        PromptExtractionDetector()
    ]