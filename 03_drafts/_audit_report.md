# 第 2.1 小節實證證據清單：獨立事實稽核與方法學審查報告

- **受稽核對象：** `03_drafts/_evidence_list.md`（第 2.1 小節最小可行試跑版：`[EV-01]` 至 `[EV-05]`）
- **對齊規格基準：** `PROJECT.md`（v1.0，2026-11-26 定錨版）之 RQ1 與方法設計規範
- **稽核時間：** 2026-12-03
- **稽核方法：** 依人類 PI 指示，本次試跑不建置亦不使用向量索引，直接逐行開啟 `01_papers/extracted_text/` 五篇原始文獻全文檔與對應 `02_notes/cards/` 舊卡片進行獨立反查。

---

## 一、 稽核聲明與上下文隔離說明

1. **獨立隔離審查立場：** 本報告由「事實稽核與方法審稿人（Fact Auditor & Critic）」於與實證檢索員及撰稿員完全隔離之獨立上下文中完成。本審查員未讀取任何檢索員之推理歷程或辯護對話，所有判定均 100% 獨立依據 `01_papers/extracted_text/` 原文實證、`02_notes/cards/` 舊卡片文本、`02_notes/research_gap_statement.md` 與 `PROJECT.md`（v1.0）研究方法標準作出。
2. **權限遵循聲明：** 本次審查僅對指定唯讀檔案進行檢視，未更動 `_evidence_list.md`、`01_papers/` 或 `02_notes/` 任何檔案，僅產出本報告於 `03_drafts/_audit_report.md`，靜候人類 PI 於 **HITL Gate 2** 裁決。
3. **審計總體發現摘要：**
   - **事實層高度可信（舊卡片幻覺清查成果顯著）：** `_evidence_list.md` 成功識別並徹底修正了 `02_notes/cards/` 五張舊卡片中極為嚴重的數據與引文幻覺（詳見各條目勘誤複核），5 筆條目之作者、年份、期刊、樣本數、統計檢定值、行號錨點與英文逐字引文均獲 `01_papers/extracted_text/` 原文支持，**無嚴重錯引（`[疑似錯引]` 歸零）**；僅存在少數**統計符號標註提示（如 $b$ vs. $\beta$）與中文譯詞精準度微瑕**。
   - **方法論與外推層存在明顯風險（須於 HITL Gate 2 裁決收斂）：** 若直接以現有 5 筆證據起草第 2.1 小節，將面臨兩項核心危機：(a) **脈絡過度外推（`[推論過度]`）**：從 2008 年入口網站 INE、IG 高粉網紅／商業業配、以及以色列匿名士兵告白板，直接躍升推論至「台灣 Threads 演算法推薦下一般大眾對個人帳號國軍日常貼文之正向破冰」；(b) **關鍵構面缺口與理論衝突（`[證據不足]`）**：缺少 Threads 平台實證、缺少「演出真實性逆火」平衡文獻、缺少台灣軍民防衛心理實證，且 `[EV-01]`、`[EV-03]`、`[EV-04]` 三者對「真實性」與「來源可信度」之構面重疊與因果定序存在內在矛盾。

---

## 二、 四態判定總表（Fact Audit & Scope Critique Summary）

> 判定標準說明：**事實層**核對書目、樣本、統計檢定值、行號與逐字引文；**論證／外推層**審查 `PROJECT.md` RQ1 適配度、邊界限制是否遭跨情境濫用，以及 2.1 小節是否欠缺對照實證。

| 證據編號 | 文獻作者 (年份) | 事實層判定 | 論證與外推層判定 | 舊卡片勘誤複核 | 核心稽核摘要與風險定級 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`[EV-01]`** | Sussman & Siegal (2003) | **`[通過]`** *(附符號與信度註記)* | **`[通過]`** | **屬實**（舊卡片誤記 $N=212$ 與 SEM） | 事實數據、行號與 3 段引文 100% 相符。論證用途精準定錨其「單向工作建議電郵」邊界，未過度外推。需注意原文 Line 329 用 $\beta$、Line 359 用 $B$，且來源可信度於第二步迴歸僅 $p=0.10$。 |
| **`[EV-02]`** | Kim, Chen, & Gil de Zúñiga (2013) | **`[通過]`** *(附 $b$ vs. $\beta$ 符號註記)* | **`[推論過度]`** ＋ **`[證據不足]`** | **屬實**（舊卡片誤記 $N=1,120$ 與中介 $0.22$） | 完訪 $N=1,159$、OLS $N=952$ 與所有數據及引文 100% 相符。原文正文誤印小寫 `b` 而 Table 1 Note 載明為標準化 `betas`，清單處理正確但宜加註。惟將 2008–2009 年入口網站數據直接界定 Threads 演算法偶然暴露屬外推過遠。 |
| **`[EV-03]`** | Lee & Eastin (2021) | **`[通過]`** *(附依變項譯詞修正)* | **`[推論過度]`** | **屬實**（舊卡片誤記 $N=280/352/410$ 與 $r=0.58$） | 四階段樣本、75.31% 解釋力、CFA 適配度與 Table 5 數據完全相符；惟將 `purchase intention` 譯為「推薦採用／購買意圖」易生混淆。論證面忽略樣本為美國年輕女性評核 Forbes 網紅、未移除商業 `Truthful endorsements` 維度，且與 `Source Credibility` 在 `Expertise` 構面重疊。 |
| **`[EV-04]`** | Roth-Cohen, Segev, & Liu (2025) | **`[通過]`** *(附題項與譯詞註記)* | **`[推論過度]`** | **屬實**（舊卡片虛構 2x2 實驗與 $N=388$） | Qualtrics 調查 $N=310$、SEM 適配度與路徑係數完全相符；惟 `Post Objectivity` 實測題項僅問「事實性／客觀性」而非「正反雙面陳述」，且「購買意圖」不宜泛化譯為「行為意圖」。論證面存在與 RQ1 **因果定序矛盾**（該文將專業度列為真實性前因、誠實可信度列為後果）。 |
| **`[EV-05]`** | Stern & Ben Shalom (2021) | **`[通過]`** *(附單句譯義修正)* | **`[推論過度]`** ＋ **`[證據不足]`** | **屬實**（舊卡片虛構 $N=850$ 與 `82.4%/90%`） | 2018 年 1–9 月約 800 則篩選約 300 則貼文、2 位訪談與引文皆精準無誤；惟 Line 126「呈現非戰士中心偏誤」應修正為「打破戰士中心偏誤」。論證面將「面向現役同袍之匿名 FB 告白板」類比至「面向外部大眾之個人 Threads 貼文」，且忽略原文中軍服熱舞遭公眾痛批（Line 193）之逆火證據。 |

---

## 三、 逐條 `[EV-01]`～`[EV-05]` 原文反查與方法論審查明細

### `[EV-01]` Sussman & Siegal (2003)
- **原文檔案：** `01_papers/extracted_text/2003_Sussman_Informational_Influence_in_Organiza.md`（*Information Systems Research*, 14(1), 47–65）
- **對照舊卡片：** `02_notes/cards/card_2003_sussman_information_adoption_model.md`
1. **逐字逐數反查結果：**
   - **書目與樣本：** 兩位作者 Stephanie Watts Sussman 與 Wendy Schneier Siegal（Line 29, 55）；第一階段訪談 $N=40$（Line 205，46 位預約、6 位取消，Line 227）；第二階段向 178 位顧問寄發問卷、63 位回傳（35% 回收率，Line 259），54 位繳回兩封電郵＋5 位繳回一封電郵（另 3 位未附實際電郵），最終僅以第一批電郵 Cohort 1 進行分析，有效樣本 $n=59$（Line 291, 309, 313）。**100% 相符。**
   - **統計檢定值核對：**
     - 有用性迴歸（Line 329）：$F=8.25, p=0.001, \text{Adj. } R^2=0.20, \text{d.f.}=2,57$；論點品質 $\beta=0.34, t=2.73, p=0.01$；來源可信度 $\beta=0.24, t=1.94, p=0.05$。**相符。**
     - 資訊採用對有用性單迴歸（Line 331）：$F=18.91, p=0.001, \text{Adj. } R^2=0.22, \text{d.f.}=1,58$。**相符。**
     - 完全中介模型（Line 359）：整體 $F=6.95, p=0.001, \text{Adj. } R^2=0.22, \text{d.f.}=3,56$；有用性 $B=0.40, t=4.18, \text{Sig. } T=0.001$；論點品質 $B=0.11, t=1.15$、來源可信度 $B=0.08, t=0.98$（均不顯著）。**相符。**
   - **英文引文核對：** 三段引文（Lines 61, 359, 415）與原文一字不差（僅 PDF 連字 `inﬂuence` 標準化為 `influence`）。
   - **舊卡片勘誤複核：** 舊卡片（Lines 79, 89–91, 94–100）確實虛構了「四家顧問與工程機構、$N=212$、SEM 分析、$\beta=0.53/0.28/0.68$、$R^2=0.46$」及兩段不存在的 Quote。**勘誤紀錄屬實。**
2. **事實精準度與方法學細部審查：**
   - **統計符號與原文瑕疵提示：** (1) 原文 Line 329 使用標準化「beta coefficient」，但 Line 359 報告最終模型係數時改寫為大寫 `B`（`_evidence_list.md` 忠實照錄 $\beta$ 與 $B$，值得肯定，撰稿時應維持此區分）；(2) 原論文在自由度上本身有印刷誤差（$n=59$ 時殘差自由度應為 56/57/55，原作者卻誤印為 57/58/56）；(3) 在 Baron & Kenny 第二步迴歸中（Line 335），來源可信度對資訊採用之直接效果實際僅為 $\beta=0.14, t=1.57, p=0.10$（嚴格來說未達 $\alpha=0.05$ 顯著水準），且依變項「資訊採用」3 題內部一致性偏低（Table 3, Line 327 載 $\alpha=0.6412$；Appendix III, Line 511 載 $\alpha=0.6520$）。
   - **外推審查（`[通過]`）：** `_evidence_list.md` 未將該文過度外推為社群動態驗證，反而準確利用其 Line 415「noninteractional recipient behaviors, in response to a single mediated message」之方法限制，作為必須修正 IAM 邊界之立論依據，邏輯穩健。

---

### `[EV-02]` Kim, Chen, & Gil de Zúñiga (2013)
- **原文檔案：** `01_papers/extracted_text/2013_Kim_Stumbling_upon_news_on_the_Internet.md`（*Computers in Human Behavior*, 2013）
- **對照舊卡片：** `02_notes/cards/card_2013_kim_incidental_news_exposure.md`
1. **逐字逐數反查結果：**
   - **書目與樣本：** 三位作者姓名與所屬機構（Line 29–31）；美國 UT Austin Media Research Lab 網路調查（2008 年 12 月 15 日至 2009 年 1 月 5 日，Line 117），有效完訪 $N=1,159$，AAPOR RR3 = 22.8%（Line 119），Table 1 階層迴歸有效樣本 $N=952$（Line 197）。**100% 相符。**
   - **統計檢定值核對：** INE 對線下參與 `.086*`（$p<.05$）與線上參與 `.240***`（$p<.001$）；REU 對線下 `-.131***` 與線上 `-.143***`；線上參與交互作用 $\text{REU} \times \text{INE} = -.131^{***}, \Delta R^2=1.5\%, p<.05$（註：原文 PDF 轉 Markdown 於 Line 157, 183, 191 將負號擷取為空白，但 Line 157 正文 `negatively and significantly related` 與 Line 203 說明皆證實為負值）。**100% 相符。**
   - **英文引文核對：** 三段引文（Lines 75, 155, 203）完全逐字相符，且 `_evidence_list.md` 細心保留原文誤植 `incidental new [sic] exposure`。
   - **舊卡片勘誤複核：** 舊卡片（Lines 78, 88–90, 93–99）確實虛構了「$N=1,120$、$\beta=0.36$、高出傳統新聞 44%、間接效果 $=0.22$」及兩段不存在的 Quote（原文完全未進行中介分析）。**勘誤紀錄屬實。**
2. **事實精準度與方法學細部審查：**
   - **統計符號 $b$ vs. $\beta$ 查核註記：** 原文第 4 節正文（Lines 155–157）誤以小寫 `b` 標示係數（如 `b = .086`, `b = .240`），然 Table 1 註腳（Line 197）白紙黑字載明：**「coefficients are standardized regression coefficients (betas)」**。`_evidence_list.md` 英文引文保留 `b`、中文摘要譯為 $\beta$ 屬正確還原，但建議撰稿員於文內或註腳說明此原文符號出入，以免審查者比對正文 Line 155 時產生疑慮。另該樣本女性佔 67%（高於當時美國人口普查 52.8%，Line 227），且調查時間距今已近 18 年（2008–2009）。
   - **外推與缺口審查（`[推論過度]` ＋ `[證據不足]`）：** `_evidence_list.md` Line 58 推論該文可「界定 Threads 資訊接收場域……一般社會大眾在休閒滑動社群時多出於低資訊成本、非目的性的『偶然暴露』情境」。然而，Kim et al. (2013) 測量之 INE 題項為「搜尋引擎（Google）、入口網站頭條（AOL/Yahoo!）、個人 Email、論壇、部落格、初代 SNS、廣告與即時通訊」（Line 139），其機制反映早期網頁導航之副產品；這與當代 **Meta Threads 基於 Instagram 社交圖譜擴展、純文字演算法（For You）推播與短互動生態**存在根本技術與注意力機制差異。僅靠 2008 年入口網站資料界定 Threads 場域屬過度外推，必須補充 Threads 專論實證（如 `Bonifazi et al., 2025`、`李岱樺, 2025`）。

---

### `[EV-03]` Lee & Eastin (2021)
- **原文檔案：** `01_papers/extracted_text/2021_Lee_Perceived_authenticity_of_social_me.md`（*Journal of Research in Interactive Marketing*, 15(4), 822–841）
- **對照舊卡片：** `02_notes/cards/card_2021_lee_influencer_authenticity_scale.md`
1. **逐字逐數反查結果：**
   - **書目與程序：** 作者 Jung Ah Lee & Matthew S. Eastin（Lines 25–27）；四步驟開發程序：項目生成 $N=58$、審查 $N=16$、Study 1 EFA $N=473$（641 份篩除至 473 份，美國 18–29 歲 IG 使用者，女性 76%）、Study 2 CFA $N=311$（317 份排除 6 份，平均 23 歲，女性 81%）（Lines 121–167）。**100% 相符。**
   - **統計檢定值核對：** 五維度累計解釋變異量 75.31%，Sincerity 單獨解釋 44.19%（Lines 157, 217）；CFA 適配度 $\chi^2(125)=285.17, p<0.001, \chi^2/df=2.28, \text{CFI}=0.97, \text{TLI}=0.96, \text{SRMR}=0.04, \text{RMSEA}=0.06$（Line 169）；效標效度 Sincerity 對態度 $\beta=0.38, t=6.92, p<0.001$、追蹤 $\beta=0.27, t=4.63, p<0.001$、購買意圖 $\beta=0.24, t=3.44, p<0.01$（Table 5 載 $p=0.001$）；Truthful endorsements $\beta=0.20, 0.23, 0.26, p<0.01$；Visibility 均不顯著（$p=0.09, 0.17, 0.89$）（Lines 323, 351）。**100% 相符。**
   - **英文引文核對：** 三段引文（Lines 83, 115, 327）完全逐字相符。
   - **舊卡片勘誤複核：** 舊卡片（Lines 78, 88–90, 93–99）確實虛構了「EFA $N=280$、CFA $N=352$、效標 $N=410$、$\chi^2/df=1.84$、知覺有用性 $r=0.58$」及假引文。**勘誤紀錄屬實。**
2. **事實精準度與方法學細部審查：**
   - **譯詞精準度瑕疵：** `_evidence_list.md` Line 77 將原文 `purchase intention`（Lines 313, 323, 351）譯為「**推薦採用／購買意圖**」。Lee & Eastin (2021) 僅測量購買該網紅推薦產品或品牌的意圖（"buy products or brands recommended by the influencer"），**並未測量 IAM 所指之「資訊採用（information adoption）」**。增列「推薦採用」四字易誤導撰稿員將商業購買意圖等同於資訊採納，建議正名為「購買意圖（purchase intention）」。
   - **外推審查（`[推論過度]`）：**
     1. **研究對象與樣本偏差：** 原文 Study 2 刺激物係從 **Forbes 頂級網紅名單**選取時尚、美妝、娛樂、健身四大商業類目之高知名度 SMI（Line 159），且兩研究受試者均為 18–29 歲、76%–81% 為女性之美國 IG 用戶。將「年輕女性評鑑 Forbes 商業網紅」量表直接套用至「台灣跨年齡層社會大眾評鑑基層軍人素人文字貼文」，若無充分轉譯與題項刪修說明，難逃過度外推質疑。
     2. **題項內容與軍事非商業情境衝突：** PASMI 第二維度 `Truthful endorsements`（Lines 191–199）4 題全數測量「業配廣告誠實度」（如 *"Although they post ads, they give meaningful insights into the products"*），與基層國軍日常非業配分享完全不相容。
     3. **與來源可信度構念重疊（重大方法風險）：** PASMI 第四維度 `Expertise`（Lines 211, 259）與 `[EV-01]` Sussman & Siegal (2003) 中 `Source Credibility` 的 `Competence-Based` 子構面（Lines 273, 469–475）在語意與測量題項上高度重疊。此外，原文 `Visibility`（揭露生活艱辛與缺陷）對三項依變項皆不顯著（$p=.09, .17, .89$），此一重要反證暗示「僅靠暴露軍旅苦悶或日常缺陷」未必自動轉化為正向態度，`_evidence_list.md` 第 2.1 小節用途段未充分正視此一負面計量訊號。

---

### `[EV-04]` Roth-Cohen, Segev, & Liu (2025)
- **原文檔案：** `01_papers/extracted_text/2025_Roth-Cohen_The_effect_of_non-celebrity_influen.md`（*International Journal of Advertising*, 44(6), 1017–1039）
- **對照舊卡片：** `02_notes/cards/card_2025_rothcohen_non_celebrity_influencers.md`
1. **逐字逐數反查結果：**
   - **書目與樣本：** 作者 Osnat Roth-Cohen、Sigal Segev 與 Yu Liu（Lines 27, 47）；Qualtrics 美國 IG 使用者（追蹤非名人 SMI），376 人填答、剔除 32 名未通過篩選與 34 名未通過注意力檢核，有效 $N=310$（平均 29.0 歲，女性 53.9%，Line 167）。**100% 相符。**
   - **統計檢定值核對：** 二階段 CFA（$\chi^2(329)=801.23, \text{RMSEA}=.068, \text{CFI}=.93, \text{SRMR}=.04$, Line 193）與 SEM（$\chi^2(449)=1078.52, \text{RMSEA}=.067, \text{CFI}=.90, \text{SRMR}=.078$, Line 225）；路徑係數：Expertise $\beta=.55, p<.001$、Post Objectivity $\beta=.14, p<.05$、Congruence $\beta=.36, p<.001$、Authenticity $\rightarrow$ Trustworthiness $\beta=.83, p<.001$、Trustworthiness $\rightarrow$ Attitude $\beta=.68, p<.001$、Attitude $\rightarrow$ Purchase intention $\beta=.83, p<.001$（Lines 227, 287）。兩題 Post Objectivity 之 $\alpha=.61, \text{AVE}=.48$（Table 2, Line 205）。**100% 相符。**
   - **英文引文核對：** 四段引文（Lines 69, 227, 287, 305）完全逐字相符。
   - **舊卡片勘誤複核：** 舊卡片（Lines 78, 88–90, 93–99）確實虛構了「2x2 實驗設計、$N=388$、$M=5.42$ vs. $4.18$、降低懷疑 51.4%、Prolific 樣本」及假引文。**勘誤紀錄屬實。**
2. **事實精準度與方法學細部審查：**
   - **題項操作化與譯詞精準度提醒：**
     1. `_evidence_list.md` Line 101/107 將 `Post Objectivity` 詮釋為「貼文**客觀雙面性**／客觀呈現**正反面**真實日常」。但核對原文 Table 2（Line 205），該構念僅有兩題（`entirely factual` 與 `very objective`），**並未實質測量「正反兩面敘事（two-sidedness）」**，雙面陳述僅出現於文獻推論段（Line 135）。撰稿時應避免宣稱該研究實證測量了「雙面呈現」。
     2. Line 102 將結果段（Line 287）的 `purchase intention`（$\beta=.83, p<.001$）譯為「行為意圖」；建議比照 `[EV-03]` 精確標註為「購買意圖（purchase intention）」。
   - **外推與架構矛盾審查（`[推論過度]`）：**
     1. **與 `PROJECT.md` RQ1 存在核心因果序衝突：** `PROJECT.md` RQ1 設定「敘事真實性」與「來源親歷可信度」為**並列前因**，共同影響診斷性知覺有用性。然而 `[EV-04]` 模型明確將 `Expertise`（傳統來源可信度構面）放在真實性**之前**（前因，$\beta=.55$），而將 `Trustworthiness`（傳統來源可信度另一構面）放在真實性**之後**（中介／後果，$\beta=.83$）。第 2.1 小節若同時將 `[EV-01]` 與 `[EV-04]` 並列作為 RQ1 的前因基礎而不交代因果序差異，將產生嚴重的理論自相矛盾。
     2. **「最喜愛網紅」基準偏誤 vs. 偶然暴露情境：** 原文要求受試者回想「自己最喜愛（favorite）的非名人追蹤網紅」（Lines 173, 177），受眾本就具備高度正向偏好與擬社會關係；這與在 Threads 上偶然滑到陌生基層官兵貼文（受眾可能帶有體制懷疑或服役負面記憶）之心理啟動條件截然不同，直接套用「去活化說服知識」機制屬於情境跨度過大。

---

### `[EV-05]` Stern & Ben Shalom (2021)
- **原文檔案：** `01_papers/extracted_text/2021_Stern_Confessions_and_Tweets_Social_Medi.md`（*Armed Forces & Society*, DOI: `10.1177/0095327X19859304`）
- **對照舊卡片：** `02_notes/cards/card_2021_stern_idf_confessions_tweets.md`
1. **逐字逐數反查結果：**
   - **書目與資料規模：** 作者 Nehemia Stern & Uzi Ben Shalom（Line 25）；線上出版 2019、卷期 2021（Line 39 標 `© The Author(s) 2019`，YAML 標 2021）；追蹤兩個私營 FB 社團 *IDF Tweets*（約 360,000 追蹤者）與 *IDF Confessions*（約 36,000 追蹤者）（Line 93–99）；2018 年 1–9 月約 800 則貼文中篩選約 300 則反映基層士兵與初級軍官日常經驗之貼文（Line 105–107），輔以 2 位訪談（*IDF Tweets* 管理員與前 IDF 發言人辦公室分部主管，Line 113）及 2017 年第 46 屆 IDF Ombudsman 報告（Line 115, 327）；歸納三大張力（Line 51）。**100% 相符。**
   - **英文引文核對：** 三段引文（Lines 47, 49, 235）完全逐字相符。
   - **舊卡片勘誤複核：** 舊卡片（Lines 79, 89–91, 94–100）確實虛構了「兩年追蹤、$N=850$ 則貼文、24 位訪談、82.4% 平凡日常小事、留言支持率超過 90%」及假引文。**勘誤紀錄屬實。**
2. **事實精準度與方法學細部審查：**
   - **關鍵語意翻譯勘誤：** `_evidence_list.md` Line 126 寫道：「呈現『非戰士中心偏誤（warrior-centric bias）』的平庸日常現實」。此譯文語法易造成誤解。原文 Line 81 原意為：「A study of social networking in military contexts also works to **push back against** what can be termed the 'warrior-centric' bias in social scientific accounts of the military.」意即既有軍事社會科學研究過度聚焦作戰暴力（存在「戰士中心偏誤」），而本研究分析非戰鬥與後勤官兵的日常貼文，旨在**反駁／突破（push back against）此一「戰士中心偏誤」**，而非貼文「呈現了非戰士中心偏誤」。建議修正譯文。
   - **外推與缺口審查（`[推論過度]` ＋ `[證據不足]`）：**
     1. **發訊者內部同袍社群 vs. 外部大眾接收端：** *IDF Confessions* 與 *IDF Tweets* 係「面向 IDF 現役官兵」之 Facebook 群組（Line 93），且貼文經過粉專管理員預先篩選幽默／有趣題材（Lines 101–103）；這與 Threads 上基層官兵以**具名個人帳號**直接暴露在一般平民大眾（非同袍）演算法資訊流中的風險與解讀機制完全不同。
     2. **選擇性提取正面破冰功能，忽略同文中的負面逆火證據：** `[EV-05]` 原文自身即記錄了軍人社群貼文引發強烈負面評價的實例——例如 2018 年邊境緊張時期士兵著軍服跳「Kiki Challenge」影片遭同袍與民眾痛斥「disgusting... doesn't add any honor to our army」（Line 193），以及匿名揭露自傷傾向與軍官性玩笑（Lines 165–177, 215）。第 2.1 小節若僅將 `[EV-05]` 用作「日常敘事＝正面現實參照與破冰」之單向論據，將遺漏基層自發揭露可能帶來的**形象損耗與逆火風險**。
     3. **徵兵制度與地緣政治脈絡差異：** 以色列為全民義務役且身處高強度常態軍事衝突社會，與台灣志願役／一年期義務役並行及政黨／兩岸政治敏感脈絡存在制度差異，不可無條件類比。

---

## 四、 第 2.1 小節方法學與理論缺口批判

針對第 2.1 小節目標標題（`2.1 偶然暴露下的破冰機制：IAM 理論邊界修正與軍旅敘事真實性（Perceived Authenticity）之整合`）與 `PROJECT.md` RQ1，現有 `[EV-01]` 至 `[EV-05]` 五篇文獻作為最小可行證據包，仍存在以下四大關鍵對照文獻缺口（`[證據不足]`）與一項核心模型結構衝突：

### 1. 關鍵缺口一：Threads 平台生態與演算法偶然暴露實證付之闕如（`[證據不足]`）
- 現有證據橫跨企業 Email（2003）、美國入口網站調查（2008–2009）、美國 IG 網紅（2021, 2025）與以色列 FB 社團（2018），**完全沒有一篇研究 Meta Threads 平台**。
- **可從既有館藏補齊之錨點：** `01_papers/extracted_text/` 中已收錄 `2025_Bonifazi_Defining,_Detecting,_and_Characteri.md`（分析 Threads 以純文字內容為核心卻承接 Instagram 社交圖譜擴展之獨特平台機制）與 `2025_李岱樺_探討Z世代社群媒體用戶持續使用意圖之影響因素—以Thread.md`（$N=357$，證實台灣 Threads Z 世代用戶主要受「資訊性社會影響／資訊實用價值」驅動，而非單純規範性同儕迎合）。若未納檢此二篇，2.1 小節對 Threads「偶然暴露」之場域描述將缺乏實證底座。

### 2. 關鍵缺口二：缺乏「演出真實性（Performed Authenticity）」與逆火懷疑文獻（`[證據不足]`）
- `[EV-03]` 與 `[EV-04]` 皆偏向論證「真實性 $\rightarrow$ 正向信任與說服」，僅呈現象徵「真實性紅利（Authenticity Premium）」，卻未在 2.1 小節建立「破冰何時會失敗／引發逆火」之理論對照。
- 參照 `PROJECT.md`（§3.2, §5）與 `02_notes/research_gap_statement.md`（§1.1），館藏已有 **`2026_Luebke_“Vote_for_Me,_I_Am_Authentic”_Perf.md`**（$N=855$，系統剖析社群平台上如何透過文字與視覺元素策略性「表演真實性」），並有 **`2025_龔承萱_Threads社群網站使用者行為模式之研究-以國軍台中某單位.md`**（揭示國軍官兵使用 Threads 之內部規範與保防限制）及 **`2025_蔡亭宇_自嘲式迷因對國軍品牌形象感知之影響_幽默感知、品牌真實性與品.md`**（$N=150$）。缺少此類文獻對照，2.1 小節將難以防禦口試委員「若閱聽人懷疑基層軍人貼文實為政戰擺拍或公關表演該如何解釋」之核心質問。

### 3. 關鍵缺口三：缺少「診斷性知覺有用性（Diagnostic Value）」與 IAM 延伸至組織形象之橋樑（`[證據不足]`）
- 在現有 5 筆證據中，僅 `[EV-01]` 實際測量「知覺有用性（工作建議之任務決策有用性）」；`[EV-03]` 與 `[EV-04]` 僅測態度、追蹤與商業購買意圖；`[EV-05]` 無受眾端測量。**現有證據清單尚未提供「非任務型日常分享為何能被受眾評價為具備『診斷組織真實樣貌』之有用性」的直接文獻橋樑**，亦未納入 `PROJECT.md` 所列之 IAM 連結形象文獻（`2024_Işık_The_Effect_of_Social_Media_Marketin.md`, $N=204$）或台灣公眾軍民資訊不對稱實證。

### 4. 關鍵缺口四：缺乏台灣國軍體制封閉性與先驗防衛心理之本土實證依據（`[證據不足]`）
- 第 2.1 小節論述核心為「克服體制防衛心理的破冰機制」，然而現有 5 筆證據無一涉及台灣社會大眾對國軍之既有印象與防衛心態（如 `PROJECT.md` 所列 `2022_李冠成_民眾對國軍印象不佳的成因及影響_次級資料的驗證與探索運用.md` 或 `2024_劉秀貞_...md`）。若不在 2.1 小節首段補入台灣國軍體制形象阻力實證，「破冰」一詞恐被口試委員視為僅屬推論假設而無實證前提。

### 5. 核心理論架構衝突警示（致論文口試風險最高點）：「敘事真實性」與「來源可信度」之構念區辨與因果定序矛盾
- 現有 `[EV-01]`、`[EV-03]`、`[EV-04]` 三篇文獻對 **Perceived Authenticity** 與 **Source Credibility** 的關係存在三種互相衝突的理論界定：
  1. **`[EV-01]`（Sussman & Siegal, 2003）：** 將 `Source Credibility` 界定為 `Competence（Expertise） + Trustworthiness`（Line 273），並作為預測有用性之獨立自變項。
  2. **`[EV-03]`（Lee & Eastin, 2021）：** 主張 Authenticity 優於狹隘的 Credibility（Line 83），卻又把 `Expertise` 直接納為 PASMI 五維度之一（Line 115）。
  3. **`[EV-04]`（Roth-Cohen et al., 2025）：** 將 `Expertise` 置為 Authenticity 之**前因**（$\beta=.55$），並將 `Trustworthiness` 置為 Authenticity 之**後果中介**（$\beta=.83$）。
- **方法學後果：** 若 `PROJECT.md` RQ1 將「敘事真實性」與「來源親歷可信度」並列為自變項（並預計納入後續 CFA 與階層迴歸／PROCESS Macro），而不事先釐清兩者構念邊界，不僅在 2.1 小節文獻推導時會出現「`[EV-04]` 說真實性推升可信度，但 RQ1 模型卻讓兩者並列預測有用性」的邏輯打架，更會導致問卷施測時兩個自變項產生嚴重區別效度失敗（AVE < MSV）或 VIF 多重共線性。

---

## 五、 呈交人類 PI 於 HITL Gate 2 裁決之具體建議

為使第 2.1 小節達成嚴謹通過標準並為後續問卷構念操作化鋪路，謹請人類 PI 於 **HITL Gate 2** 就以下四項具體行動進行裁決：

1. **【裁決一：確定「敘事真實性」與「來源親歷可信度」之理論邊界與假說定序】**
   - **選項 A（維持 RQ1 並列自變項設計，嚴格切分構念）：** 撰寫 2.1 小節時，明確採納 `Lee & Eastin (2021)` 中去除商業 `Truthful endorsements` 與重疊 `Expertise` 之後的「**真誠未矯飾／去演出化自我揭露（Sincerity / Unpolished Self-Disclosure）**」來操作化「敘事真實性」；並將「來源親歷可信度」嚴格限定於「**基層服役親歷專業度與第一手目擊可信度（First-hand Experiential Expertise & Trustworthiness）**」。同時於引用 `[EV-04]` 時，明確界定僅取其「非名人素人去活化說服知識」機制，而不採其將 Expertise 與 Trustworthiness 分置於真實性前後端之 SEM 排序（或於文字中交代研究取徑之區別）。
   - **選項 B（調整理論路徑為連續中介）：** 依 `[EV-04]` 修正為「來源親歷知識／客觀性 $\rightarrow$ 敘事真實性 $\rightarrow$ 來源誠實可信度／診斷性有用性」。 *(註：若選 B 須同步微調 `PROJECT.md` RQ1 表述。)*

2. **【裁決二：授權補檢索第 2.1 小節 3–4 筆關鍵對照文獻以消弭 `[證據不足]`】**
   - 建議先由具終端權限者執行 `python scripts/paper_retriever_mcp.py build` 建置本機向量索引，並責成實證檢索員從既有 `01_papers/extracted_text/` 館藏中增補以下直接錨點至證據包：
     1. **Threads 演算法與台灣受眾錨點：** `2025_Bonifazi_...md`、`2025_李岱樺_...md`（替代或補強 2008 年 `[EV-02]` 跨平台落差）。
     2. **演出真實性逆火風險錨點：** `2026_Luebke_...md`（平衡 `[EV-03]`/`[EV-04]` 單向真實性樂觀論，並呼應 `[EV-05]` Line 193 軍服熱舞逆火個案）。
     3. **台灣國軍體制防衛心態本土錨點：** `2022_李冠成_...md`（佐證為何國軍場域存在高體制防衛阻力，必須引入破冰機制）。
     4. *（選配確認）* `2024_Işık_...md` 與 `2025_蔡亭宇_...md` 若規劃集中於第 2.2／2.3 小節論述「有用性 $\rightarrow$ 採用 $\rightarrow$ 組織形象」，建議於第 2.1 節導言明確定界分工，並在第 2.1 節補入對「診斷性知覺有用性（Diagnostic Value）」概念轉譯之論證（或檢索 `2007_Park_...md` 等線上評論診斷性文獻）。

3. **【裁決三：責成修正 `_evidence_list.md` 三處文字與譯詞精準度微瑕】**
   - `[EV-02]`：加註說明原文正文（Lines 155–157）印為小寫 `b`，係依據 Table 1 Note（Line 197）確認為標準化迴歸係數 $\beta$，且資料蒐集於 2008–2009 年入口網站時期。
   - `[EV-03]`（Line 77）與 `[EV-04]`（Line 102）：將 `purchase intention` 統一正名為「購買意圖（purchase intention）」，刪除「推薦採用」或泛化之「行為意圖」譯法；並於 `[EV-04]` Line 101/107 註明 `Post Objectivity` 實測題項為「事實性／客觀性（factual / objective）」，正反雙面陳述屬作者理論推演而非實測題項。
   - `[EV-05]`（Line 126）：將「呈現『非戰士中心偏誤』的平庸日常現實」修正為「**反駁／打破既有的『戰士中心偏誤（warrior-centric bias）』**，呈現非戰鬥與後勤人員的平庸日常現實」。

4. **【裁決四：第 2.1 小節進入撰稿前之「實證主張退縮界線」】**
   - 在未補入 Threads 本土與台灣國軍接收端實證前，撰稿員於第 2.1 小節**嚴禁**將 `[EV-02]`～`[EV-05]` 寫成「已證實台灣一般大眾在 Threads 上會正向接受國軍日常分享」；所有論述必須嚴守「**推論性理論假設建構（hypothesized boundary extension）**」口吻，明確承認商業網紅、早期入口網站與以色列匿名同袍社團之跨場域推論邊界，並以此順理成章導出本研究實證檢驗 RQ1 之必要性。
