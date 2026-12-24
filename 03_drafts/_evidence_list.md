# 第 2.1 小節實證證據清單（最小可行試跑版）

- **試跑小節標題：** `2.1 偶然暴露下的破冰機制：IAM 理論邊界修正與軍旅敘事真實性（Perceived Authenticity）之整合`
- **對應研究問題（RQ1）：** 在 Threads 去中心化偶然暴露情境下，基層官兵敘事真實性與來源親歷可信度如何作為破冰機制，影響受眾評估國軍真實樣貌之診斷性知覺有用性（Informational & Diagnostic Value）？
- **雙語檢索關鍵詞紀錄（`literature-workflow:search_paper_chunks`, `top_k: 5`）：**
  1. `"information adoption model argument quality source credibility perceived usefulness social media brand image"`
  2. `"incidental news exposure social media algorithmic feed entertainment political engagement"`
  3. `"perceived authenticity scale performed authenticity non-celebrity social media influencers credibility"`
  4. `"grassroots military social media narratives soldiers everyday confessions authenticity"`
- **檢索狀態與事實查證聲明：**
  - 呼叫 `search_paper_chunks` 時，系統四輪均回傳：`「本地向量索引庫尚未建置，請先執行 python scripts/paper_retriever_mcp.py build 建庫。」`
  - 因實證檢索員權限邊界嚴禁執行索引建置或修改外部目錄，本清單所有條目均誠實標明實際查證來源：**直接逐行核閱 `01_papers/extracted_text/` 全文原檔，並與 `02_notes/cards/` 及 `02_notes/literature_matrix.md` 進行交叉比對**。
  - **重要勘誤聲明：** 交叉比對過程中發現工作區既有部分舊閱讀卡片（`02_notes/cards/`）所載樣本數、統計檢定值或引文與 `01_papers/extracted_text/` 原文存在落差（例如 `Sussman & Siegal, 2003`、`Kim et al., 2013`、`Lee & Eastin, 2021`、`Roth-Cohen et al., 2025`、`Stern & Ben Shalom, 2021`）。本清單嚴格遵照 `PROJECT.md` 零幻覺規範，**所有數據、統計值、章節頁碼與原文關鍵句均 100% 逐字取自 `01_papers/extracted_text/` 原文**，並於各條目來源欄位明確註記原卡片勘誤處。

---

## `[EV-01]`
- **作者 (年份)：** Sussman & Siegal (2003) — Stephanie Watts Sussman & Wendy Schneier Siegal
- **來源檔名與章節／頁碼／Chunk 標籤：**
  - 實際查證來源（向量索引庫尚未建置，非來自 `vector_index.json`）：`01_papers/extracted_text/2003_Sussman_Informational_Influence_in_Organiza.md`（`paper_id: EXT-46`；*Information Systems Research*, 14(1), 47–65）
  - 具體章節／頁碼／行號錨點：Abstract（p. 47, Line 61）；Methods（pp. 53–55, Lines 201–261）；Quantitative Analysis and Results — Hypothesis Testing Using OLS（pp. 57–58, Lines 329–359）；Discussion（p. 61, Line 415）
  - 交叉比對卡片：`02_notes/cards/card_2003_sussman_information_adoption_model.md`（勘誤紀錄：舊卡片誤記定量樣本為 $N=212$ 與 $\beta=0.53/0.28/0.68$，原文實際為 63 位顧問回傳問卷、Cohort 1 有效分析樣本 $n=59$）
- **原文關鍵句摘錄：**
  > "The research integrates the Technology Acceptance Model (Davis 1989) with dual-process models of informational influence (e.g., Petty and Cacioppo 1986, Chaiken and Eagly 1976) to build a theoretical model of information adoption. This model highlights the assessment of information usefulness as a mediator of the information adoption process."（Abstract, p. 47, Line 61）
  >
  > "These findings, taken together, indicate pure mediation of both of the independent variables in the model, argument quality and source credibility, by the mediator usefulness."（Quantitative Analysis and Results, p. 58, Line 359）
  >
  > "It should be noted that this research is limited to noninteractional recipient behaviors, in response to a single mediated message."（Discussion, p. 61, Line 415）
- **繁體中文事實摘要：**
  - 該研究以兩階段田野設計檢驗跨國會計顧問公司之工作建議電郵採納行為（第一階段半結構訪談 $N=40$；第二階段問卷回收 63 份、因第二封電郵信度不足僅以第一批電郵 Cohort 1 進行檢定，有效分析樣本 $n=59$）。
  - OLS 迴歸顯示，論點品質（$\beta=0.34, t=2.73, p=0.01$）與來源可信度（$\beta=0.24, t=1.94, p=0.05$）共同顯著正向預測知覺有用性（$F=8.25, p=0.001, \text{Adj. } R^2=0.20, \text{df}=2,57$）；知覺有用性顯著正向預測資訊採用（$F=18.91, p=0.001, \text{Adj. } R^2=0.22, \text{df}=1,58$），且完全中介（pure mediation）論點品質與來源可信度對資訊採用之效果（納入有用性後，整體模型 $F=6.95, p=0.001, \text{Adj. } R^2=0.22$，有用性 $B=0.40, t=4.18, p=0.001$，兩自變項均轉為不顯著）。
  - 方法邊界：作者明確指出研究侷限於組織內部單一工作建議電郵之「非互動性接收行為」（noninteractional recipient behaviors），其外推範圍僅限於電郵內容之知識採納。
- **對映理論群與 2.1 小節論證用途：**
  - 對映理論群：`1. 資訊採用模型與雙歷程說服（IAM & ELM）`。
  - 2.1 小節論證用途：作為第 2.1 小節之理論起點與邊界標定依據——一方面確立「前因線索 $\rightarrow$ 知覺有用性（完全中介）$\rightarrow$ 資訊採用」之經典認知傳導骨幹；另一方面藉由其「組織內部主動諮詢任務型建議、單向非互動電郵」的方法邊界，凸顯傳統 IAM 無法直接解釋開放社群平台中非目的性瀏覽與體制防衛心理下之資訊評價，為後續引入偶然暴露與真實性感知提供理論修正切口（直接支撐 RQ1）。

---

## `[EV-02]`
- **作者 (年份)：** Kim, Chen, & Gil de Zúñiga (2013) — Yonghwan Kim, Hsuan-Ting Chen, & Homero Gil de Zúñiga
- **來源檔名與章節／頁碼／Chunk 標籤：**
  - 實際查證來源（向量索引庫尚未建置，非來自 `vector_index.json`）：`01_papers/extracted_text/2013_Kim_Stumbling_upon_news_on_the_Internet.md`（`paper_id: EXT-43`；*Computers in Human Behavior*, 2013）
  - 具體章節／行號錨點：2.1 Incidental news exposure and political participation（Line 75）；3.1 Data（Line 119）；4. Results & Table 1（Lines 155–203）
  - 交叉比對卡片：`02_notes/cards/card_2013_kim_incidental_news_exposure.md`（勘誤紀錄：舊卡片誤記樣本為 $N=1,120$ 與 $\beta=0.36$、中介效果 $0.22$；原文實際為完成線上調查 $N=1,159$、表 1 階層迴歸分析有效樣本 $N=952$）
- **原文關鍵句摘錄：**
  > "Active seeking of information requires individuals to pay information costs (e.g., time, effort, and money), while the alternative route of getting information – accidental exposure to news and information – allows people to obtain information without seeking it and without paying much cost for it."（Section 2.1, Line 75）
  >
  > "As predicted, incidental new [sic] exposure was significantly associated with offline political participation (b = .086, p < .05) and online political participation (b = .240, p < .001)."（Section 4. Results, Line 155）
  >
  > "In other words, individuals who used less entertainment (i.e., lower REU) tended to participate more in political activities than those who used more entertainment (i.e., higher REU) if they were accidentally exposed to news more often."（Section 4. Results, Line 203）
- **繁體中文事實摘要：**
  - 該研究運用美國全國成人網路調查樣本（完訪 $N=1,159$，AAPOR RR3 = 22.8%；階層 OLS 迴歸有效樣本 $N=952$），檢驗網路「偶然新聞暴露」（Incidental News Exposure, INE）與「相對娛樂使用」（Relative Entertainment Use, REU）對公共／政治參與之影響。
  - 在控制人口變項、政黨認同強度、政治效能感、新聞媒體使用與人際討論後，INE 對線下參與（$\beta=.086, p<.05$）與線上參與（$\beta=.240, p<.001$）均呈顯著正向關聯；相對地，REU 對線下（$\beta=-.131, p<.001$）與線上參與（$\beta=-.143, p<.001$）均呈顯著負向關聯。
  - 在線上參與模型中，$\text{REU} \times \text{INE}$ 交互作用顯著（$\beta=-.131, p<.001, \Delta R^2=1.5\%, p<.05$），顯示娛樂導向較高者在偶然接觸公共資訊後較不容易進一步投入線上參與。
  - 方法邊界：橫斷面自我報告問卷設計（無法完全排除因果倒置，且該資料蒐集於早期入口網站與初代社群網絡時期，非當代演算法動態推播資訊流）。
- **對映理論群與 2.1 小節論證用途：**
  - 對映理論群：`3. Threads 平台生態與偶然資訊接觸（Threads & Incidental Exposure）`。
  - 2.1 小節論證用途：界定 Threads 資訊接收場域與傳統 IAM 主動資訊搜尋前提之根本差異——一般社會大眾在休閒滑動社群時多出於低資訊成本、非目的性的「偶然暴露」情境；同時亦揭示純娛樂取向受眾會降低深層參與（REU 負向調節），因此更需在偶然接觸瞬間具備能突破注意力防線的「破冰機制」（即軍旅敘事真實性與親歷可信度），使受眾願意由消極滑過轉向評估貼文之診斷性有用價值（支撐 RQ1）。

---

## `[EV-03]`
- **作者 (年份)：** Lee & Eastin (2021) — Jung Ah Lee & Matthew S. Eastin
- **來源檔名與章節／頁碼／Chunk 標籤：**
  - 實際查證來源（向量索引庫尚未建置，非來自 `vector_index.json`）：`01_papers/extracted_text/2021_Lee_Perceived_authenticity_of_social_me.md`（`paper_id: EXT-29`；*Journal of Research in Interactive Marketing*, 15(4), 822–841）
  - 具體章節／頁碼／行號錨點：Authenticity, how it differs from source credibility（p. 824, Line 83）；Domains of perceived authenticity of SMIs（p. 826, Line 115）；Study 1 & Study 2（pp. 826–833, Lines 123–169, 323–351）；Discussion（pp. 832–834, Lines 327, 365）
  - 交叉比對卡片：`02_notes/cards/card_2021_lee_influencer_authenticity_scale.md`（勘誤紀錄：舊卡片誤記 EFA $N=280$、CFA $N=352$ 與知覺有用性 $r=0.58$；原文實際為 Study 1 EFA $N=473$、Study 2 CFA $N=311$，依變項為對 SMI 態度、追蹤意圖與購買意圖，未測量知覺有用性）
- **原文關鍵句摘錄：**
  > "This notion of a match between the presented and true self is what distinguishes authenticity from credibility, which centers on expertness and trustworthiness (Lee, 2020). Credibility is a rather narrow concept given that it stems from traditional mass communication research, which confines the functions of mediated communication to information exchange and persuasion (Lee, 2020)."（Literature Review, p. 824, Line 83）
  >
  > "On the basis of the above literature review, we define perceived SMI authenticity as the extent to which consumers perceived SMIs to be kindhearted (sincerity), engage in intrinsically motivated brand endorsements (truthful endorsements), reveal personal information about themselves (visibility), are naturally talented in their area of expertise (expertise), and are distinct from other SMIs (uniqueness)."（Literature Review, p. 826, Line 115）
  >
  > "Sincerity emerged as the most dominant factor, explaining the greatest amount of variance. Sincerity had a consistent impact on all three dependent variables and was the strongest predictor for attitude towards the SMI and intention to follow the SMI."（Discussion, p. 832, Line 327）
- **繁體中文事實摘要：**
  - 該研究歷經項目生成（$N=58$）、受訪者審查（$N=16$）、Study 1 EFA 精簡（$N=473$，美國 18–29 歲 Instagram 使用者）與 Study 2 CFA 驗證（$N=311$），建立包含 18 題項、五維度（Sincerity、Truthful endorsements、Visibility、Expertise、Uniqueness）的社群媒體意見領袖知覺真實性量表（PASMI）。
  - 五維度累計解釋變異量達 75.31%，CFA 適配度良好（$\chi^2(125)=285.17, p<0.001, \chi^2/df=2.28, \text{CFI}=0.97, \text{TLI}=0.96, \text{SRMR}=0.04, \text{RMSEA}=0.06$）。
  - 效標效度迴歸顯示，真誠坦率（Sincerity，解釋 44.19% 變異量）是最核心維度，顯著正向預測受眾對發文者態度（$\beta=0.38, t=6.92, p<0.001$）、追蹤意圖（$\beta=0.27, t=4.63, p<0.001$）與推薦採用／購買意圖（$\beta=0.24, t=3.44, p<0.01$）；而誠實推薦（Truthful endorsements）亦顯著預測三項依變項（$\beta=0.20, 0.23, 0.26, p<0.01$），僅展現生活困境或個人私事之可見度（Visibility）在控制其他維度後未達顯著直接效果（$p=0.09, 0.17, 0.89$）。
  - 理論界定：作者明確區分「真實性（Authenticity）」與傳統「來源可信度（Source Credibility）」，指出前者強調呈現自我與真實自我的契合，並涵蓋互動媒介中的關係性與情感連結，克服了傳統可信度僅聚焦資訊交換與說服之狹隘框架。
- **對映理論群與 2.1 小節論證用途：**
  - 對映理論群：`2. 真實性感知與演出真實性（Perceived & Performed Authenticity）`。
  - 2.1 小節論證用途：提供本研究將「軍旅敘事真實性（Perceived Authenticity）」引入 IAM 模型作為獨立於傳統「來源可信度」之外之核心前置構念的理論合法性——既論證真實性感知捕捉了社群互動下「真誠未矯飾（Sincerity）」與「非外在利益驅動」之感知，也為問卷量表構面操作化（尤其是 Sincerity 與 Expertise/Visibility 區辨）奠定計量根基（支撐 RQ1）。

---

## `[EV-04]`
- **作者 (年份)：** Roth-Cohen, Segev, & Liu (2025) — Osnat Roth-Cohen, Sigal Segev, & Yu Liu
- **來源檔名與章節／頁碼／Chunk 標籤：**
  - 實際查證來源（向量索引庫尚未建置，非來自 `vector_index.json`）：`01_papers/extracted_text/2025_Roth-Cohen_The_effect_of_non-celebrity_influen.md`（`paper_id: EXT-33`；*International Journal of Advertising*, 44(6), 1017–1039）
  - 具體章節／頁碼／行號錨點：Abstract & Introduction（Lines 51, 69–71）；Method（Lines 167–185）；Results & Figure 1（Lines 133, 193, 225–227, 287）；Discussion（Lines 303–305）
  - 交叉比對卡片：`02_notes/cards/card_2025_rothcohen_non_celebrity_influencers.md`（勘誤紀錄：舊卡片誤將本研究標為 2x2 實驗設計且 $N=388$，並誤記 $M=5.42$ vs. $4.18$ 與不實 Quote；原文實際為 Qualtrics 線上問卷調查結合二階段 CFA/SEM，有效樣本 $N=310$）
- **原文關鍵句摘錄：**
  > "The current research focuses on non-celebrity SMIs because they are ordinary individuals who gain a reputation from their ability to create and disseminate high-quality content on social media and are perceived as more authentic than celebrities whose motivation to endorse products is primarily commercial (Gräve and Bartsch 2022)."（Introduction, Line 69）
  >
  > "Specifically, SMIs’ expertise is positively associated with consumer perception of their perceived authenticity (β = .55, p <.001), supporting H1. Additionally, perceived post objectivity is positively related to perceived SMIs’ authenticity (β = .14, p <.05)."（Results, Line 227）
  >
  > "It is also found that SMIs’ perceived authenticity is positively related to their perceived trustworthiness (β = .83, p <.001), which is positively associated with consumer attitude toward the post (β = .68, p <.001)."（Results, Line 287）
  >
  > "Thus, perceived authenticity elicits a sense of trust among followers that the influencer (i.e. the source) is making valid assertions (McCracken 1989). It mitigates the negative effects of consumers’ persuasion knowledge (Friestad and Wright 1994), reduces their tendency to activate coping mechanisms such as skepticism toward advertising (Audrezet, de Kerviler, and Moulard 2020), and leads to positive attitudes and behavioral intentions."（Discussion, Line 305）
- **繁體中文事實摘要：**
  - 該研究透過 Qualtrics 線上問卷收集 $N=310$ 位追蹤非名人社群意見領袖（non-celebrity SMIs）之美國 Instagram 使用者資料（平均年齡 29.0 歲，女性佔 53.9%），以二階段 CFA 與 SEM 檢驗非名人真實性之前因與說服路徑（結構模型適配度 $\chi^2(449)=1078.52, \text{RMSEA}=.067, \text{CFI}=.90, \text{SRMR}=.078$）。
  - 實證顯示，在控制年齡、性別、教育與家庭收入後，非名人來源的經驗專業度（Expertise, $\beta=.55, p<.001$）、貼文客觀雙面性（Post Objectivity, $\beta=.14, p<.05$）及領域契合度（Congruence, $\beta=.36, p<.001$）均顯著正向預測知覺真實性（Perceived Authenticity）。
  - 知覺真實性進一步極顯著正向預測受眾對來源誠實性／可信度（Perceived Trustworthiness, $\beta=.83, p<.001$），進而提升貼文態度（$\beta=.68, p<.001$）與行為意圖（$\beta=.83, p<.001$）。
  - 理論機制指出，非名人創作者因具一般日常身分與親身經驗，其客觀平衡的分享能去活化受眾的「說服知識防衛」（persuasion knowledge）與懷疑態度，讓受眾相信該來源所言為有效主張。
  - 方法邊界：採非機率抽樣且要求受試者針對自己「最喜愛」的非名人創作者填答，可能帶有正向基準偏誤；貼文客觀性僅由 2 題構成（$\alpha=.61, \text{AVE}=.48$）。
- **對映理論群與 2.1 小節論證用途：**
  - 對映理論群：`2. 真實性感知與演出真實性（Perceived & Performed Authenticity）`（橋接 `1. IAM & ELM` 之來源可信度構面）。
  - 2.1 小節論證用途：精準解釋第 2.1 小節所謂「破冰機制」之心理作用路徑——一般基層官兵猶如社群中的「非名人素人」，當其具備服役親歷知識（Expertise）並能客觀呈現正反面真實日常（Post Objectivity）時，所激發的知覺真實性能顯著推升來源可信度並抑制閱聽人對「體制宣傳／公關說服」的防衛懷疑，促使偶然滑到的受眾願意將貼文視為診斷國軍真實樣貌的有效證據（直接支撐 RQ1）。

---

## `[EV-05]`
- **作者 (年份)：** Stern & Ben Shalom (2021) — Nehemia Stern & Uzi Ben Shalom（線上先行出版 2019，期刊卷期 2021）
- **來源檔名與章節／頁碼／Chunk 標籤：**
  - 實際查證來源（向量索引庫尚未建置，非來自 `vector_index.json`）：`01_papers/extracted_text/2021_Stern_Confessions_and_Tweets_Social_Medi.md`（`paper_id: EXT-45`；*Armed Forces & Society*, DOI: `10.1177/0095327X19859304`）
  - 具體章節／行號錨點：Abstract & Introduction（Lines 27, 47–51）；Social Networking and the Warrior-Centric Bias（Line 83）；Method（Lines 93–117）；Conclusion（Lines 229, 235, 243）
  - 交叉比對卡片：`02_notes/cards/card_2021_stern_idf_confessions_tweets.md`（勘誤紀錄：舊卡片誤記為追蹤兩年 $N=850$ 則貼文、24 位訪談以及量化「82.4% 日常小事／90% 留言支持率」；原文實際為 2018 年 1–9 月從約 800 則貼文中篩選出約 300 則聚焦士兵日常經驗之貼文進行質性主題敘事分析，輔以 2 位關鍵人士訪談與官方監察報告對照，並無前述量化百分比）
- **原文關鍵句摘錄：**
  > "To address this issue, we apply an anthropological outlook that privileges a “ground-up” view of social media activity. This perspective treats social media posts as ethnographic evidence that can be used to distinctly highlight the everyday “realities and necessities” (Geertz, 2008, p. 323) of military service as expressed by enlisted soldiers and junior officers, as opposed to the more official social media messages expressed by IDF command authorities."（Introduction, Line 47）
  >
  > "We argue that the social media activity of these IDF personnel reflects the quotidian experiences of military life in ways that reverberate beyond the strictly ideological or political aspects of their service. On the one hand, soldiers can express criticism of the military, and deep frustration at how its disciplinary bureaucracy can so easily diminish individual desire. On the other hand, these posts also offer a lighthearted (and even positive) commentary on a commonly shared rite of passage and offer emotional support to other soldiers."（Introduction, Line 49）
  >
  > "Yet for the rank and file enlisted soldiers and junior officers who compose the majority of the IDFs manpower, so much of the Israeli military experience has little to do with either the politics of military occupation or the ethics of asymmetrical warfare. Their experiences of military life revolve around the more banal tensions surrounding military structure, bureaucracy, personal independence, and discipline. Social media offers a unique medium for examining these kinds of issues in real time."（Conclusion, Line 235）
- **繁體中文事實摘要：**
  - 該研究採數位民族誌與整體主題敘事分析（holistic thematic "connecting strategy"），分析以色列國防軍（IDF）兩個由民間私營管理之非官方 Facebook 社群（*IDF Tweets* 約 36 萬追蹤者、*IDF Confessions* 約 3.6 萬追蹤者），從 2018 年 1 至 9 月約 800 則貼文中篩選約 300 則直接反映基層士兵與初級軍官日常經驗之貼文與留言，並輔以網站管理員、前 IDF 發言人辦公室分部主管訪談及 2017 年國防監察報告（46th IDF Ombudsman's report）交叉佐證。
  - 研究歸納基層官兵日常敘事圍繞三大結構張力：(1) 服役強度與其暫時性（intensity vs. impermanence）；(2) 個人脆弱、挫敗感與僵化軍事官僚體制間之衝突（individual vs. bureaucratic structure）；(3) 指揮體系紀律距離與同袍親密感之拉鋸（distance vs. familiarity）。
  - 研究發現，佔軍隊多數的基層戰鬥與非戰鬥後勤官兵，在非官方社群上透過幽默吐槽、生活怨言與情感互助呈現「非戰士中心偏誤（warrior-centric bias）」的平庸日常現實，顯著區別於軍方官方社群所塑造的意識形態或防禦性公關象徵訊息。
  - 方法邊界：為以色列全民義務役制度脈絡下之質性民族誌研究，貼文經過粉專管理員篩選且不包含後備軍人與高階軍官，亦未對外部一般民眾進行量化效果檢驗。
- **對映理論群與 2.1 小節論證用途：**
  - 對映理論群：`4. 去中心化軍事傳播與基層日常敘事（Grassroots Military UGC）`。
  - 2.1 小節論證用途：為本研究界定「去中心化基層官兵微敘事」的實質文本內涵——正因軍事組織長期存在「官方神話／戰士中心形象」與「體制封閉性」，基層官兵於非官方社群平台自發揭露的平庸日常、體制抱怨、幽默自嘲與真實情緒，恰好提供了官方公關渠道所缺乏的「由下而上」現實參照，使受眾得以據此評估軍隊真實樣貌，從而連結至診斷性知覺有用性（支撐 RQ1 並銜接台灣 Threads 本土實證需求）。

---

## 本次試跑檢索限制與後續建議（給團隊與主控代理）
1. **向量索引未建置限制：** 目前 `vector_index.json` 尚未建置，致使 `search_paper_chunks` 無法回傳向量 Chunk 標籤。後續若需擴大檢索第 2.2、2.3 小節（例如 `Işık, 2024`、`Bonifazi et al., 2025`、`Luebke & Engelmann, 2026`、`蔡亭宇, 2025`、`李冠成, 2022` 等），建議由具備終端執行權限之代理或研究者先行建置本機向量索引（`python scripts/paper_retriever_mcp.py build`）。
2. **舊卡片資料品質風險提示：** 此次交叉比對已實證發現部分既有 `02_notes/cards/` 卡片存在統計值與引文錯置（推測係早期批次產卡幻覺所致）；後續章節取證時，所有撰稿代理與事實查核員應嚴格以 `01_papers/extracted_text/` 原文及本 `_evidence_list.md` 為唯一事實基準，切勿未經複核直接沿用舊卡片數據。
