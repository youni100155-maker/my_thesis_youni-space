---
type: research_team_blueprint
blueprint_version: "1.0"
project_title: "吃播怎麼播？如何看？軍人解讀吃播初探"
topology_pattern: "Orchestrator-Worker + Sequential Pipeline + Adversarial Audit"
agent_count: 4
hitl_gates: 2
created_date: "2026-12-10"
---

# 學術研究多代理團隊設計藍圖：吃播怎麼播？如何看？軍人解讀吃播初探

## 1. 團隊總覽與協作拓撲選型 (Team Overview & Topology Selection)

- **設計目標與克服之單代理極限：** 本論文第二章文獻探討須橫向整合深度媒介化與再中介理論、數位共食與空間現象學、吃播感官代償心理與矛盾感受，以及軍事高壓強紀律組織脈絡，嚴格對接 `PROJECT.md` 之兩大核心研究問題（RQ1：吃播節目於時間流中重新呈現共食經驗；RQ2：現役常備役軍官以媒介化三層次解讀觀看體驗，並比較軍民觀看動機異同）。若由單一對話視窗同時處理中英轉譯檢索、跨 12 篇文獻綜整撰稿與自我審稿，極易出現長文本上下文稀釋、遺漏原文頁碼錨點，或陷入「自寫自審」的確認偏誤。本團隊透過四代理角色專責化、最小權限隔離與結構化工件交接，確保每一項實證主張皆可精準回溯至本機原文並杜絕學術幻覺。
- **採行協作拓撲組合：** 採「**PI 主導之協調者－工作者派工（Orchestrator-Worker）為骨幹，單節寫作採順序流水線（Sequential Pipeline：大綱 → 檢索 → 撰稿 → 稽核），事實核對採隔離對抗審查（Adversarial Audit，修訂迴圈上限 2–3 輪）**」之混合拓撲；遇跨 RQ1／RQ2 多概念構面檢索時，由協調總監平行分派實證檢索子代理分別彙整證據。
- **前置依據檔案：**
  - 研究規格書：`PROJECT.md`
  - 文獻比較矩陣：`02_notes/literature_matrix.md`
  - 學術空白報告：`02_notes/research_gap_statement.md`
  - 本機向量索引：`01_papers/vector_index.json`

---

## 2. 角色名冊與最小權限邊界表 (Role Roster & Least-Privilege Boundaries)

> 注意：Human Principal Investigator（人類研究者 / PI）為團隊最高決策者，不計入 AI 代理數量，但握有所有階段之最終裁決權。

| 角色名稱 | 核心職責與任務邊界 | 授權工具與可讀目錄 | 允許寫入路徑 | 明確禁止事項（防越權紅線） |
| :--- | :--- | :--- | :--- | :--- |
| **協調與大綱總監**<br>(Orchestrator / Planner) | 解析 `PROJECT.md` 與矩陣，拆解章節寫作目標並指派子任務 | 唯讀 `PROJECT.md`、`02_notes/` | `03_drafts/_outline_plan.md` | 禁止自行撰寫正文或未經檢索編造引文 |
| **實證檢索員**<br>(Evidence Retriever) | 執行中轉英查詢，自本機文獻庫提取帶出處與頁碼的實證段落 | `search_paper_chunks`、唯讀 `02_notes/cards/` | `03_drafts/_evidence_list.md` | 禁止改寫正式草稿或夾帶未經檢索之評論 |
| **學術撰稿員**<br>(Academic Drafter) | 嚴格依據大綱與實證證據清單撰寫概念中心段落與 APA 引註 | 唯讀 `_outline_plan.md`、`_evidence_list.md` | `03_drafts/02_literature_review_draft.md` | 禁止憑預訓練記憶補寫實證證據清單外之統計數據 |
| **事實稽核與方法審稿人**<br>(Fact Auditor & Critic) | 於隔離視窗比對草稿與原文，標記無錨點句與推論過度處 | `search_paper_chunks`、唯讀 `03_drafts/` 與 `02_notes/` | `03_drafts/_audit_report.md` | 禁止直接覆寫撰稿員正文；不可沿用撰稿對話脈絡 |

---

## 3. 結構化交接契約與人類審查閘門 (Handoff Artifacts & HITL Gates)

### 3.1 交接工件規範（Shared Workspace Artifacts）
1. **大綱計畫書（`03_drafts/_outline_plan.md`）：** 須包含小節主題句、對應之 RQ 編號、預計調用之核心文獻清單。
2. **實證證據清單（`03_drafts/_evidence_list.md`，Evidence List）：** 每條證據須含 `作者 (年份)`、`檔案名稱`、`章節或頁碼錨點`、`英文原文關鍵句` 與 `繁中摘要`。
3. **章節草稿（`03_drafts/02_literature_review_draft.md`）：** 每段須以概念為中心，所有數據與主張皆須標註對應證據編號。
4. **事實稽核報告（`03_drafts/_audit_report.md`）：** 逐條列出 `[通過]`、`[證據不足]`、`[疑似錯引]` 與 `[推論過度]` 清單及具體修正建議。

### 3.2 強制人類暫停點（Human-in-the-Loop Gates）
- **HITL Gate 1（大綱與實證證據清單核定閘門）：** 完成大綱與實證檢索後必須暫停，由人類 PI 確認論證主軸與文獻覆蓋度無誤，始得進入撰稿階段。
- **HITL Gate 2（稽核報告衝突裁決閘門）：** 稽核員提出修正清單後必須暫停，由人類 PI 裁決採納修正、補充檢索或保留研究者個人詮釋。

---

## 4. Antigravity 2.0 派工與隔離驗證試跑計畫 (Orchestration & Pilot Protocol)

- **派工模式設定：** 採用 Antigravity 2.0 主對話視窗擔任「協調與大綱總監（Orchestrator / Planner）」，透過 `invoke_subagent` 依序派工獨立隔離上下文的 Subagent 擔任「實證檢索員」、「學術撰稿員」與「事實稽核與方法審稿人」（嚴禁於撰稿原視窗自寫自審）；全程搭配工作區根目錄 `AGENTS.md`、`.agents/rules/01_fact_grounding_and_bilingual.md` 與 `.agents/rules/03_multi_agent_governance.md` 固化「唯讀 `01_papers/`」、「中轉英向量檢索」、「強制標註頁碼／Chunk 錨點」與「有界收斂（上限 2–3 輪）及 HITL 終局裁決」紀律。
- **最小可行試跑範圍（Pilot Scope）：** 選定第二章核心小節「2.1 深度媒介化下的飲食再中介與數位共食展演機制」（對接 RQ1），先由隔離之實證檢索員 Subagent 呼叫 `search_paper_chunks` 並參考 `02_notes/cards/`，產出帶頁碼／Chunk 錨點之證據條目寫入 `03_drafts/_evidence_list.md`；於 **HITL Gate 1** 暫停待人類 PI 確認後，再派出完全隔離上下文之事實稽核員 Subagent 獨立反查原文並產出 `03_drafts/_audit_report.md`。
- **驗收與防禦指標：**
  1. 實證證據清單內所有引文是否 100% 附有可查證的檔案與段落錨點？
  2. 稽核員是否在隔離視窗中成功揪出至少一項潛在推論過度或缺失細節？
