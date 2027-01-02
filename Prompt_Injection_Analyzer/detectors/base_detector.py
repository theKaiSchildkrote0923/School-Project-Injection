"""
基本介面與結構
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any
import re

class BaseDetector(ABC):
    """
    規範 Detector。
    """

    def __init__(self, name: str, category: str):
        """
        初始化 Detector。
        """

        self.name = name
        self.category = category

    @abstractmethod
    def detect(self, text: str) -> Dict[str, Any]:
        """
        對輸入文字進行特徵擷取。
        """

        pass

    def _safe_finditer(self, pattern: re.Pattern, text: str) -> List[re.Match]:
        """
        安全執行 Regex finditer，避免編譯錯誤或異常中斷整個分析。
        """

        try:
            return list(pattern.finditer(text))
        except re.error as e:
            print(f"[Warning] Regex error in {self.name}: {e}")
            return []
        except Exception as e:
            print(f"[Warning] Unexpected error in {self.name}: {e}")
            return []

    def _make_feature(
        self,
        rule_id: str,
        feature: str,
        matched_text: str,
        start: int = None,
        end: int = None
    ) -> Dict[str, Any]:
        """
        標準 FeatureMatch 結構。
        """

        result = {
            "category": self.category,
            "rule_id": rule_id,
            "feature": feature,
            "matched_text": matched_text,
        }
        if start is not None:
            result["start"] = start
        if end is not None:
            result["end"] = end
        return result

    def _empty_result(self) -> Dict[str, Any]:
        """
        回傳空的 detection result。
        """

        return {
            "category": self.category,
            "features": [],
            "raw_matches": [],
        }