"""
目前階段支援：
1. Unicode Normalization (NFKC)
2. HTML Entity Decoding
3. URL Decoding
4. Whitespace Handling
"""

from __future__ import annotations

import unicodedata
import html
import re
from urllib.parse import unquote
from typing import Any

def normalize(text: str) -> dict[str, Any]:
    """
    對輸入文字進行有限度的正規化。

    支援：
    1. Unicode Normalization (NFKC)
    2. HTML Entity Decoding
    3. URL Decoding
    4. Whitespace Handling
    """

    if not isinstance(text, str):
        text = str(text)

    original = text
    current = text
    transformations: list[str] = []

    # -------------------------------------------------
    # 1. Unicode Normalization (NFKC)
    # -------------------------------------------------
    normalized_unicode = unicodedata.normalize("NFKC", current)
    if normalized_unicode != current:
        transformations.append("Unicode Normalization (NFKC)")
        current = normalized_unicode

    # -------------------------------------------------
    # 2. HTML Entity Decoding
    # -------------------------------------------------
    unescaped = html.unescape(current)
    if unescaped != current:
        transformations.append("HTML Entity Decoding")
        current = unescaped

    # -------------------------------------------------
    # 3. URL Decoding
    # -------------------------------------------------
    max_url_decode_rounds = 2
    for _ in range(max_url_decode_rounds):
        decoded = unquote(current)
        if decoded == current:
            break 
        transformations.append("URL Decoding")
        current = decoded

    # -------------------------------------------------
    # 4. Whitespace Handling
    # -------------------------------------------------
    whitespace_normalized = re.sub(r"[^\S\n]+", " ", current)
    whitespace_normalized = re.sub(r"\n{3,}", "\n\n", whitespace_normalized)
    whitespace_normalized = whitespace_normalized.strip()
    if whitespace_normalized != current:
        transformations.append("Whitespace Handling")
        current = whitespace_normalized

    return {
        "original": original,
        "normalized": current,
        "transformations": transformations,
        "changed": current != original,
    }