# Grok 出題
# def safe_divide(a, b):
#     """是否可進行除法運算"""
#     try:
#         a / b
#     except ZeroDivisionError:
#         return "無法除以零"
#     except TypeError:
#         return "型別錯誤"
#     else:
#         return a / b
#     finally:
#         print("計算結束")
# 訂正
def safe_divide(a, b):
    """嘗試進行除法，成功回傳結果，失敗回傳錯誤訊息。"""
    try:
        result = a / b # 更常見：直接 return，不用 else
    except ZeroDivisionError:
        return "無法除以零"
    except TypeError:
        return "型別錯誤"
    else:
        return result
    finally:
        print("計算結束")

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide(10, "2"))