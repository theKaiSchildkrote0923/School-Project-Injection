from .basic import to_lower

def remove_punctuation(text: str):
    """移除標點符號"""
    table = str.maketrans("", "", ",.!?")
    result = text.translate(table)
    return result

def clean_and_lower(text: str):
    """先移除標點再轉小寫"""
    # return to_lower(remove_punctuation(text))
    # 訂正
    cleaned = remove_punctuation(text)
    return to_lower(cleaned)