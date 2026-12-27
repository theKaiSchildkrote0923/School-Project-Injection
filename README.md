
# Prompt Injection Analyzer

> 藉學校自主學習課堂，探討 Injection 的原理，著重了解 Prompt Injection，並以 Python 開發簡易的 Rule-based Prompt Injection Analyzer，嘗試將理論知識轉化為實際應用。

---

## 1. 專案簡介（Project Overview）

本專案為高中自主學習計畫，研究主題為 **Prompt Injection**，首先了解 Injection 漏洞，再進一步了解結合 LLM 所衍生的 Prompt Injection 問題。

在學習過程中，從 SQL Injection、Command Injection、XSS 等傳統 Injection 出發，理解攻擊者如何利用系統對輸入資料的處理方式，使其產生非預期的行為。接著將研究範圍延伸至 LLM，探討模型在處理使用者指令與外部資料時，可能產生的安全問題。

除了理論學習，本專案亦實際開發一項簡易的 **Rule-based Prompt Injection Analyzer**，使用簡易文字分析與規則判斷，初步辨識輸入內容中可能存在的 Prompt Injection 風險。

### 專案基本資訊

| 項目 | 內容 |
| --- | --- |
| 專案名稱 | Injection 的相關探討 |
| 學習主題 | Prompt Injection |
| 專案類型 | 自主學習／資訊安全／Python |
| 開發語言 | Python |
| 工具 | VS code, ChatGPT, Grok, Claude |
| 學習期間 | 2026年9月 ~ 2027年1月 |
| 開發者 | Kai |
| 專案狀態 | 進行中 |

---

## 2. 研究動機（Motivation）

AI 技術發展快速，LLM 逐漸應用於資訊搜尋、程式開發、文件處理等等。然而，當 LLM 被應用於實際系統時，除了模型本身的能力與準確性，也衍生出了資訊安全問題。

高一自主學習時，我也以學習資安為主題，曾接觸 SQL Injection、XSS 等常見漏洞，了解到系統若無法妥善區分使用者輸入與系統指令，可能使原本應被視為資料的內容被錯誤解讀，進而產生非預期的行為。

但那次的執行過程與結果並沒有想像中順利。所以在這次自主學習，我希望以 Injeciton 為出發點，並延伸探討 Prompt Injeciton。最終，期望透過理論學習與實際程式開發，理解傳統 Injection 與 LLM 安全問題之間的關聯，並建立初步的資訊安全分析能力。

---

## 3. 自主學習目標（Objectives）

本次自主學習主要分為知識學習、技術應用和實作。

### 3.1 建立 Injection 基礎知識

- 理解 Injection 的基本概念與形成原因。
- 認識常見 Injection 類型及其運作原理。
- 理解系統輸入處理、資料解析與指令執行之間的關係。
- 比較不同 Injection 類型的異同。

### 3.2 理解 Prompt Injection 與 LLM 安全問題

- 認識 LLM 的基本運作方式及 Prompt 的角色。
- 理解 Instruction 與 Data 的區別。
- 探討 Prompt Injection 可能造成的安全風險。
- 理解 LLM 應用系統在設計上可能面臨的安全挑戰。

### 3.3 程式開發

- 學習基礎 Python 程式語言。
- 學習基礎 Regex 及文字處理技術。
- 將所學知識應用於 Rule-based Prompt Injection Analyzer 的開發。

---

## 4. 自主學習內容（Learning Contents）

本次學習依照由基礎至應用的順序，分為以下幾個部分。

### 4.1 傳統 Injection 基礎

研究傳統資訊安全領域中的 Injection 漏洞，理解攻擊者如何利用系統對輸入資料的處理方式，使資料產生非預期的解讀或執行結果。

主要學習內容：

| 主題 | 學習重點 |
| --- | --- |
| SQL Injection | 資料庫查詢語句與使用者輸入之間的安全問題 |
| Command Injection | 系統指令與外部輸入之間的安全問題 |
| XSS | 網頁應用程式對外部輸入的處理與瀏覽器端執行問題 |
| CSRF | 跨站請求偽造的原理及其與 Injection 的差異 |
| ... | ... |

### 4.2 LLM 與 Prompt Injection

在建立傳統 Injection 的基礎認識後，進一步研究 LLM 的安全問題。

主要學習內容：

- LLM 與 Prompt 的基本概念。
- Prompt Injection 的形成原因。
- Direct Prompt Injection 與 Indirect Prompt Injection。
- 系統指令與外部輸入之間的衝突。
- Prompt Injection 可能造成的安全風險。
- LLM 應用系統的安全設計與防護方向。

透過比較傳統 Injection 與 Prompt Injection，理解兩者在輸入處理、指令與資料的區分，以及系統安全設計上的相似處與差異。

### 4.3 Instruction 與 Data

為進一步理解 Prompt Injection 的形成原因，研究 LLM 在處理指令與資料時所涉及的幾項重要概念。

| 主題 | 學習重點 |
| --- | --- |
| ... | ... |

這些概念不僅有助於理解 Prompt Injection，也能作為後續設計文字分析工具的知識基礎。

### 4.4 資訊安全風險評估

除了研究攻擊方式，也學習資訊安全領域中用來描述與分析風險的基本概念。

主要內容包括：

- Vulnerability、Threat、Risk、Attack 的定義與關聯。
- Threat Source 與 Threat Event。
- CIA Triad：Confidentiality、Integrity、Availability。
- Identify → Assess → Mitigate → Monitor 風險管理流程。
- Threat Modeling 與 Risk Assessment。

透過這些概念，嘗試從系統弱點、威脅來源及可能造成的影響等角度，分析 Prompt Injection 所帶來的安全問題。

---

## 5. 專案介紹與功能（Project Features）

### 5.1 專案概述

本專案的實作成果為一項簡易版 Rule-based Prompt Injection Analyzer，主要目的是將自主學習期間所接觸的 Prompt Injection 知識，應用於實際工具的開發。

工具透過分析輸入文字中的特定模式、關鍵字或其他特徵，初步判斷內容是否可能包含 Prompt Injection 相關風險，並提供分析結果。

本工具定位為學習與研究用途的輔助分析工具，而非完整的 LLM 安全防護系統。

### 5.2 主要功能

...

### 5.3 使用限制

分析結果僅供參考，不能保證輸入內容完全安全，也不能取代完整的 LLM 安全防護機制。

---

## 6. 技術架構與實作（Technical Implementation）

### 6.1 使用技術

| 技術 | 應用目的 |
| --- | --- |
| Python | 主要開發語言 |
| Regular Expression | 文字特徵辨識與模式比對 |
| ... | ... |

### 6.2 程式運作流程

初步可分為以下階段：

1. 使用者由 CMD 輸入。
2. 分析
3. 輸出分析結果。

### 6.3 專案設計與實作

...

---

## 7. 自主學習與開發過程（Development Process）

本次自主學習依照知識建立、技術學習及實際開發的順序進行。

### 7.1 學習階段

| 階段 | 學習內容 | 主要成果 |
| --- | --- | --- |
| 第一階段 | 傳統 Injection 基礎 | 建立 Injection 的基本認識 |
| 第二階段 | LLM 與 Prompt Injection | 理解 LLM 所面臨的 Injection 問題 |
| 第三階段 | Instruction、Data 與文字處理 | 建立工具開發所需的知識基礎 |
| 第四階段 | Python、Regex 等技術 | 具備初步實作能力 |
| 第五階段 | Rule-based Prompt Injection Analyzer 開發 | 完成工具的初步版本 |
| 第六階段 | 測試與修正 | ... |

### 7.2 開發過程

...

---

## 8. 遭遇的困難與解決方式（Challenges & Solutions）

...

### 8.1 理論理解上的困難

...

### 8.2 程式實作上的困難

...

### 8.3 理論與實作之間的落差

...

---

## 9. 學習成果與心得（Reflection & Outcomes）

### 9.1 學習成果

...

### 9.2 學習心得

...

---

## 10. 未來展望（Future Improvements）

...

### 10.1 工具功能改進

...

### 10.2 深入研究 LLM 安全

...

### 10.3 延伸學習方向

...

---

## 11. 專案使用方式（Usage）

...

### 環境需求

- Python：
- Operating System：
- 其他套件：

### 執行方式

...

### 使用說明

...

---

## 12. 專案結構（Project Structure）

...

---

## 13. 參考資料（References）

...

---

## 14. 致謝與 AI 使用說明（Acknowledgements & AI Usage）

...
