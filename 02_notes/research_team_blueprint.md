---
type: research_team_blueprint
blueprint_version: "1.0"
project_title: "軍服外的聲音：Threads 平台國軍敘事特性對社會大眾軍事形象感知之影響研究"
topology_pattern: "Orchestrator-Worker + Parallel Fan-Out + Sequential Pipeline + Adversarial Audit"
agent_count: 4
hitl_gates: 2
created_date: "2026-12-03"
---

# 學術研究多代理團隊設計藍圖：Threads 國軍敘事與公眾軍事形象感知研究團隊

## 1. 團隊總覽與協作拓撲選型 (Team Overview & Topology Selection)

- **設計目標與克服之單代理極限：** 本碩士論文即將進入計畫書口試定稿階段（涵蓋 Chapter 1 CARS 立論、Chapter 2 文獻探討與假說推導、Chapter 3 情境刺激物與量化問卷設計），須橫向整合 `PROJECT.md (v1.0)` 所定錨之五大理論群——資訊採用模型與雙歷程說服（IAM & ELM）、真實性感知與演出真實性（Perceived & Performed Authenticity）、Threads 偶然資訊接觸生態、去中心化基層軍事傳播，以及軍事組織形象與文武關係（涵蓋 `02_notes/literature_matrix.md` 共 60 篇閱讀卡片與 `01_papers/vector_index.json` 向量庫）。若由單一 AI 對話視窗從頭兼任檢索、大綱規劃、長文撰稿與自我審稿，極易因長上下文稀釋而混淆不同實證研究之樣本數與場域邊界（例如將商業品牌研究 Işık, 2024 的 $N=204$ 或靜態迷因研究 蔡亭宇, 2025 的 $N=150$ 錯誤外推），或在「自寫自審」中產生確認偏誤而忽略受眾先驗國防態度與演出真實性逆火風險。本團隊透過「四角色權限隔離」、「結構化 Markdown 工件交接」與「強制人類審查閘門（HITL）」，確保每個實證主張皆 100% 錨定本機原文。
- **採行協作拓撲組合：** 採「**PI 主導之協調者派工（Orchestrator-Worker）為骨幹，跨構面檢索採平行分片（Parallel Fan-Out），單節寫作採順序流水線（Sequential Pipeline），事實核對與方法審查採隔離對抗審查（Adversarial Audit）**」之混合拓撲：
  - 面對涵蓋五大理論群與 RQ1–RQ3 之跨領域證據需求時，由協調總監平行派工檢索不同構面再收斂整合；
  - 進入單一小節寫作時，嚴格依循「大綱 $\rightarrow$ 實證證據清單 $\rightarrow$ 草稿 $\rightarrow$ 隔離稽核報告」順序推進；
  - 審查與修訂迴圈依 `.agents/rules/03_multi_agent_governance.md` 設定最多 2–3 輪有界收斂，最終裁決權歸屬人類總主持人（PI）。
- **前置依據檔案：**
  - 研究規格書：`PROJECT.md` (v1.0)
  - 文獻比較矩陣：`02_notes/literature_matrix.md`（60 篇閱讀卡片綜整）
  - 學術空白報告：`02_notes/research_gap_statement.md`（CARS 四步立論與口試防禦）
  - 閱讀卡片庫：`02_notes/cards/`（60 份 Markdown 卡片）
  - 本機向量索引：`01_papers/vector_index.json`
  - 工作區治理規則：`.agents/rules/01_fact_grounding_and_bilingual.md`、`.agents/rules/03_multi_agent_governance.md`

---

## 2. 角色名冊與最小權限邊界表 (Role Roster & Least-Privilege Boundaries)

> 注意：Human Principal Investigator（人類研究者 / PI）為團隊最高決策者，不計入 AI 代理數量，掌握研究問題定調、刺激物篩選、理論詮釋與跨階段放行之最終裁決權。所有 AI 角色寫入路徑完全互不重疊，且對 `01_papers/` 與 `02_notes/` 均維持嚴格唯讀。

| 角色名稱 | 核心職責與任務邊界 | 授權工具與可讀目錄 | 允許寫入路徑（互不重疊） | 明確禁止事項（防越權紅線） |
| :--- | :--- | :--- | :--- | :--- |
| **協調與大綱總監**<br>(Orchestrator / Planner) | 解析 `PROJECT.md`、文獻矩陣與空白報告，將第二章與 RQ1–RQ3 拆解為概念導向的小節目標，調度交接流程並控管 HITL 暫停點與收斂輪次 | 唯讀 `PROJECT.md`、`02_notes/`（矩陣、空白報告、主題版圖）、`03_drafts/_audit_report.md` | `03_drafts/_outline_plan.md` | 禁止直接撰寫正式章節草稿正文或編造引文細節；禁止跳過 HITL 閘門自動推進階段；禁止修改 `01_papers/` 與 `02_notes/` 原件 |
| **實證檢索員**<br>(Evidence Retriever) | 遵循雙語中介規範，將中文理論構面（如偶然暴露、演出真實性、診斷性知覺有用性）轉譯為精確英文學術關鍵詞，自本機向量庫與閱讀卡片萃取帶精確出處與錨點之實證證據 | `search_paper_chunks`；唯讀 `01_papers/extracted_text/`、`02_notes/cards/`、`02_notes/literature_matrix.md`、`03_drafts/_outline_plan.md` | `03_drafts/_evidence_list.md` | 禁止直接以原始中文語句傳入 `search_paper_chunks`；禁止更動 `01_papers/` 原文或向量索引；禁止修改大綱、草稿或夾帶未經檢索之主觀評論 |
| **學術撰稿員**<br>(Academic Drafter) | 嚴格依據已核定之大綱與實證證據清單起草「概念中心（Concept-Centric）」段落，完整保留 APA 第七版引註與 `[EV-XX]` 證據編號，並凸顯本研究與既有文獻（如 龔承萱, 2025；蔡亭宇, 2025；Işık, 2024）之區隔 | 唯讀 `PROJECT.md`、`03_drafts/_outline_plan.md`、`03_drafts/_evidence_list.md` | `03_drafts/02_literature_review_draft.md` | 禁止憑預訓練常識補寫實證證據清單以外的文獻書目、樣本數或統計檢定值；禁止修改 `_outline_plan.md`、`_evidence_list.md` 或 `_audit_report.md`；禁止將他域結論過度外推至國軍情境 |
| **事實稽核與方法審稿人**<br>(Fact Auditor & Critic) | 於完全獨立且上下文隔離的 Subagent 脈絡中啟動，逐句核對草稿主張與本機原文及閱讀卡片是否一致，並從量化問卷效度（刺激物一致性、先驗態度／服役經驗控制、Hayes PROCESS Macro 中介調節邏輯）進行批判審查 | `search_paper_chunks`；唯讀 `01_papers/extracted_text/`、`02_notes/cards/`、`03_drafts/_evidence_list.md`、`03_drafts/02_literature_review_draft.md` | `03_drafts/_audit_report.md` | 禁止讀取撰稿員或檢索員之對話辯解脈絡（強制上下文隔離）；禁止直接覆寫 `03_drafts/02_literature_review_draft.md` 草稿正文；禁止放行無 `[EV-XX]` 錨點或數據不符之段落 |

---

## 3. 結構化交接契約與人類審查閘門 (Handoff Artifacts & HITL Gates)

### 3.1 交接工件規範（Shared Workspace Artifacts）
1. **大綱計畫書（`03_drafts/_outline_plan.md`）：** 針對每個小節明列「核心概念主題句」、「對應之 `PROJECT.md` RQ 編號（RQ1–RQ3）與五大理論群」、「共識／理論張力／研究區隔寫作軸線」，以及「中轉英待檢索查詢關鍵詞清單」。
2. **實證證據清單（`03_drafts/_evidence_list.md`，Evidence List）：** 作為本團隊執行 `.agents/rules/03_multi_agent_governance.md` 證據包錨定機制之標準化前置清單，採 `[EV-01]`、`[EV-02]` 流水編號紀錄；每筆條目必須完整包含 `作者 (年份)`、`來源檔名與章節／頁碼／Chunk 標籤`（如 `[2024_Isik.md, 3.2 Sample]` 或對應閱讀卡片）、`英文原文關鍵句摘錄（中文文獻附原文頁段摘錄）` 與 `繁體中文事實摘要`。若本機檢索段落未涵蓋所需資訊，必須明記「檢索空白」而非腦補。
3. **章節草稿（`03_drafts/02_literature_review_draft.md`）：** 全文須採概念中心寫法而非作者人名流水帳，每個實證主張與數據句尾必須同時保留 APA 第七版文內引註與對應證據編號（如 `(Sussman & Siegal, 2003) [EV-01]`），以供稽核員及程式追蹤核對。
4. **事實稽核報告（`03_drafts/_audit_report.md`）：** 逐段產出四態判定表——`[通過]`（原文與數據完全支持）、`[證據不足]`（缺乏對應原文片段或須補充檢索）、`[疑似錯引]`（作者、年份、樣本數或統計值與原文不符）、`[推論過度]`（忽略商業／西方／質性脈絡限制而過度外推），並附具體修正與補證建議。

### 3.2 強制人類暫停點（Human-in-the-Loop Gates）
- **HITL Gate 1（大綱與實證證據清單核定閘門）：** 當 `03_drafts/_outline_plan.md` 與 `03_drafts/_evidence_list.md` 產出後，協調總監必須強制暫停並向人類 PI 簡報。待 PI 確認小節論證邏輯緊扣 RQ1–RQ3、核心基石文獻（如 IAM、Perceived Authenticity、Threads 偶然暴露、國內軍事公關與國軍形象研究）覆蓋完整且無誤讀後，始得授權啟動學術撰稿員。
- **HITL Gate 2（稽核報告衝突裁決閘門）：** 當隔離上下文的事實稽核與方法審稿人產出 `03_drafts/_audit_report.md` 後，協調總監必須強制暫停並呈現所有 `[疑似錯引]`、`[證據不足]` 與 `[推論過度]` 條目。由人類 PI 裁決「退回檢索員補證」、「指示撰稿員修訂或刪除」或「保留研究者理論詮釋」，以 `[疑似錯引]` 歸零且 `[證據不足]` 全數處置完畢為定稿停損條件（對抗修訂迴圈上限 2–3 輪）。

---

## 4. Antigravity 2.0 派工與隔離驗證試跑計畫 (Orchestration & Pilot Protocol)

- **派工模式設定：** 採用 Antigravity 2.0「**主對話視窗擔任協調與大綱總監（Coordinator）＋ 透過 `define_subagent` / `invoke_subagent` 派出完全隔離上下文的子代理（Subagent）**」架構，分別啟動獨立 Subagent 執行「實證檢索員」、「學術撰稿員」與「事實稽核與方法審稿人」任務；全程搭配工作區既有規則檔 `.agents/rules/01_fact_grounding_and_bilingual.md`（強制中文轉英文關鍵詞檢索與事實錨定）及 `.agents/rules/03_multi_agent_governance.md`（強制上下文隔離、證據包追蹤與 2–3 輪有界收斂）。
- **最小可行試跑範圍（Pilot Scope）：** 選取計畫書第二章中直接回應 RQ1 的核心小節——「**2.1 偶然暴露下的破冰機制：IAM 理論邊界修正與軍旅敘事真實性（Perceived Authenticity）之整合**」，執行雙代理隔離交接演練：
  1. 協調總監先啟動獨立上下文的**實證檢索員 Subagent**，將「偶然暴露情境下的資訊採用」、「社群媒體演出真實性與逆火風險」、「非官方基層軍事敘事」轉譯為英文學術關鍵詞，呼叫 `search_paper_chunks` 並對照 `02_notes/cards/`，產出 3 至 5 筆跨篇證據條目（`[EV-01]`～`[EV-05]`）寫入 `03_drafts/_evidence_list.md`。
  2. 檢索完成後立即於 **HITL Gate 1** 暫停，呈報人類 PI 審閱證據清單並取得核可。
  3. 獲 PI 核可後，派出另一個**完全獨立且未接觸檢索對話歷史的「事實稽核與方法審稿人 Subagent」**，僅讀取 `03_drafts/_evidence_list.md` 並自行呼叫 `search_paper_chunks` 與讀取 `01_papers/extracted_text/` 反查原文，將逐條四態查核結果寫入 `03_drafts/_audit_report.md`。
- **驗收與防禦指標：**
  1. **100% 原文可追溯性：** `03_drafts/_evidence_list.md` 中每一條 `[EV-XX]` 引文與數據皆能在 `01_papers/` 或 `02_notes/cards/` 中核對到確切檔案與段落錨點，無任何未經查證的數字補齊。
  2. **隔離審查獨立性：** 事實稽核員 Subagent 在完全不接觸檢索員對話過程的情況下，能獨立使用 `search_paper_chunks` 反查原文，成功識別至少一項潛在情境限制、推論邊界或檢索缺口，並以標準四態標籤寫入 `03_drafts/_audit_report.md`。
  3. **權限隔離與閘門合規：** 試跑全程嚴格遵守四位角色寫入路徑零重疊原則，且協調總監於 HITL Gate 1 確實暫停等待人類 PI 核可後方啟動後續步驟。
