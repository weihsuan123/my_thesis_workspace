# 核心 RQs 概念心智圖與多維度文獻關鍵字群

> **研究題目：** 軍服外的聲音：Threads平台國軍敘事特性對社會大眾軍事形象感知之影響研究  
> **建立時間：** 2026-09-17  
> **歸檔位置：** `02_notes/01_RQs_concept_mindmap_and_keywords.md`  
> **對應階段：** 碩士論文 Chapter 2 文獻探討構思與計畫書口試準備

---

## 一、 研究問題（Research Questions）理論解構

```mermaid
flowchart LR
    subgraph S1["前因刺激 (Antecedents)"]
        A1["Threads 平台敘事特性<br/>(去中心化 / 第一人稱碎片化日常)"]
        A2["內容真實性 (Authenticity)<br/>(非官方修飾 / 生活真誠感)"]
        A3["來源與內容可信度 (Credibility)<br/>(同儕可靠性 / 專業經驗度)"]
    end

    subgraph S2["核心轉化機制 (Transformation)"]
        B1["RQ1: 資訊有用性認知<br/>(Perceived Usefulness)"]
        B2["RQ2: 心理轉化與評價<br/>(去神秘化 / 擬社會互動 / 情感共鳴)"]
        B3["RQ2: 資訊認同與採用<br/>(Information Adoption)"]
    end

    subgraph S3["最終組織效益 (Outcome)"]
        C1["RQ3: 國軍形象整體評價<br/>(Military Image Perception)"]
        C2["制度信任與文武關係<br/>(Civil-Military Trust)"]
    end

    A1 --> A2 & A3
    A2 & A3 -->|IAM 論點品質與來源可信度| B1
    B1 --> B2 --> B3
    B3 -->|態度轉變與溢出效應| C1 & C2

    subgraph M["干擾變項 (Moderators)"]
        D1["閱聽人服役經驗 / 性別"]
        D2["既有軍事刻板印象 / 意識型態"]
    end

    M -.-> B3
    M -.-> C1
```

### 1. RQ1：刺激與認知評價（Antecedent ➔ Perception）
* **研究問題：** 當基層官兵於 Threads 平台進行軍旅生活貼文時，其內容的真實性、可信度，如何影響社會大眾對該資訊之有用性感知？
* **核心理論：**
  * **資訊採用模型 (Information Adoption Model, IAM, Sussman & Siegal, 2003)**：論點品質 (Argument Quality，對應內容真實性) 與來源可信度 (Source Credibility) 是決定資訊有用性 (Perceived Usefulness) 的兩大支柱。
  * **精緻化可能性模型 (Elaboration Likelihood Model, ELM, Petty & Cacioppo, 1986)**：中心路徑（真憑實據的細節）與周邊路徑（發文者真實身份與同理心）。
* **機制說明：** 傳統國軍傳播常被視為具宣傳目的之官方公關；Threads 上的第一人稱非官方生活碎片，因具備未經包裝之「真誠感 (Authenticity)」與「同行者可信度 (Peer Credibility)」，有效降低資訊不對稱，顯著提升大眾對資訊之「有用性感知」。

### 2. RQ2：心理轉化與行為意向（Perception ➔ Adoption）
* **研究問題：** 社會大眾在接觸此類去中心化的新型態軍事資訊後，其內在的知覺評價如何進一步轉化，進而願意認同並主動採用該社群資訊？
* **核心理論：**
  * **擬社會互動理論 (Parasocial Interaction, PSI, Horton & Wohl, 1956)**：透過即時、個人化的文字互動，閱聽人對基層官兵建立如同朋友般的親近感。
  * **解釋水平理論 (Construal Level Theory, CLT, Trope & Liberman, 2010)**：將抽象遙遠的軍事組織（高解釋水平）拉近至具體可感的生活細節（低解釋水平 / 心理距離縮短）。
  * **認知評價理論 (Cognitive Appraisal Theory, Lazarus, 1991)**：打破嚴肅刻板印象，喚起同理心與情感共鳴。
* **機制說明：** 有用性認知透過心理距離拉近與情緒共鳴的中介作用，轉化為價值認同，進而促進資訊採用（按讚、珍藏、轉發與認知同化）。

### 3. RQ3：個體採用與組織形象外溢（Adoption ➔ Image & Reputation）
* **研究問題：** 閱聽人對軍旅資訊的採用，是否會實質影響其對於國軍形象之整體評價？
* **核心理論：**
  * **組織聲譽理論 (Organizational Reputation, Fombrun, 1996)**：公眾對組織基層人員的評價會向上匯聚至整體組織形象。
  * **文武關係與公眾信任 (Civil-Military Relations & Trust, Janowitz, 1960; Feaver, 2003)**：軍民間的透明溝通是重塑制度信任之基礎。
* **機制說明：** 大眾對非官方軍旅資訊的認同與採用，不僅限於對個別貼文者的好感，更能重塑對國軍整體的形象評價（由傳統僵化形象轉變為人性化、透明且現代化之專業組織）。

---

## 二、 概念心智圖（Mermaid Flowchart 階層架構）

```mermaid
flowchart LR
    Root(["<b>軍服外的聲音：<br/>Threads 國軍敘事與形象感知</b>"])

    %% 平台與傳播特質
    Root --> B1["<b>1. 平台與傳播特質</b><br/>(Threads Context)"]
    B1 --> B1_1["去中心化演算法<br/>(Decentralized Algorithm)"]
    B1 --> B1_2["非官方草根敘事<br/>(Grassroots Storytelling)"]
    B1 --> B1_3["去神秘化與生活感<br/>(Demystified Everydayness)"]
    B1 --> B1_4["文字為主高互動微網誌<br/>(Text-first Microblogging)"]

    %% RQ1: 刺激與評價
    Root --> B2["<b>2. RQ1: 真實性與有用性感知</b><br/>(Stimulus & Appraisal)"]
    B2 --> B2_1["內容真實性 (Authenticity)<br/>• 非官方濾鏡 (Unfiltered)<br/>• 敘事傳真度 (Narrative Fidelity)"]
    B2 --> B2_2["來源可信度 (Credibility)<br/>• 同儕可靠性 (Trustworthiness)<br/>• 親歷者專業度 (First-hand Expertise)"]
    B2 --> B2_3["資訊有用性認知 (Perceived Usefulness)<br/>• 降低資訊不對稱<br/>• 軍旅實況真實參照"]

    %% RQ2: 心理轉化與採用
    Root --> B3["<b>3. RQ2: 心理轉化與資訊採用</b><br/>(Transformation & Adoption)"]
    B3 --> B3_1["內在心理歷程 (Cognitive & Affective)<br/>• 擬社會互動 (Parasocial Interaction)<br/>• 心理距離拉近 (Construal Level Theory)<br/>• 情感共鳴與同理心 (Empathy)"]
    B3 --> B3_2["認知基模重構<br/>• 刻板印象鬆動 (De-stereotyping)<br/>• 價值認同 (Value Congruence)"]
    B3 --> B3_3["資訊採用行為 (Adoption & Action)<br/>• 認同並採信社群資訊<br/>• 社群主動轉發、互動與擴散"]

    %% RQ3: 組織效益
    Root --> B4["<b>4. RQ3: 國軍整體形象評價</b><br/>(Macro Image & Public Trust)"]
    B4 --> B4_1["軍事形象多維感知 (Image Dimensions)<br/>• 人性化與現代化評價<br/>• 組織透明度認知 (Transparency)<br/>• 專業效能 vs. 僵化科層之平衡"]
    B4 --> B4_2["文武關係外溢 (Civil-Military Outcomes)<br/>• 制度性信任 (Institutional Trust)<br/>• 社會支持度與國防認同"]

    %% 調節變項
    Root --> B5["<b>5. 調節與邊界條件</b><br/>(Moderating Factors)"]
    B5 --> B5_1["閱聽人服役經驗<br/>(現役 / 退役 / 後備 / 未役)"]
    B5 --> B5_2["人口統計特徵<br/>(性別 / Gen Z 世代差異)"]
    B5 --> B5_3["既有刻板印象與國防態度<br/>(Prior Beliefs & Defense Awareness)"]

    %% 樣式設定
    style Root fill:#2D3748,stroke:#4A5568,stroke-width:2px,color:#FFFFFF
    style B1 fill:#EBF8FF,stroke:#3182CE,stroke-width:2px,color:#2B6CB0
    style B2 fill:#FEFCBF,stroke:#D69E2E,stroke-width:2px,color:#744210
    style B3 fill:#FEEBC8,stroke:#DD6B20,stroke-width:2px,color:#7B341E
    style B4 fill:#C6F6D5,stroke:#38A169,stroke-width:2px,color:#22543D
    style B5 fill:#EDF2F7,stroke:#718096,stroke-width:1px,color:#4A5568
```

---

## 三、 多維度中英文關鍵字對照矩陣（Search Taxonomy）

| 維度編號 | 維度名稱 | 中文關鍵字群（臺灣博碩士論文、華藝線上圖書館） | 英文關鍵字群（Web of Science、Scopus、SSCI） | 代表性理論 / 衡量指標 |
| :--- | :--- | :--- | :--- | :--- |
| **維度 1** | **平台生態與敘事傳播**<br>*(Platform & Narrative)* | Threads 平台、去中心化傳播、微網誌、草根敘事、基層軍人生活、非官方發聲、自我揭露、碎片化日常、去神秘化 | Threads platform, Microblogging, Decentralized communication, Grassroots narratives, Everyday storytelling, Self-disclosure, Unfiltered narrative, Everyday militarism, Demystification | 敘事範式 (Narrative Paradigm)<br>自我揭露理論 (Self-Disclosure) |
| **維度 2** | **資訊評估與有用性**<br>*(RQ1: IAM / ELM)* | 內容真實性、來源可信度、論點品質、知覺真實度、資訊有用性、資訊品質、第一人稱視角、專業可靠度 | Perceived authenticity, Source credibility, Argument quality, Information usefulness, Information adoption model (IAM), Elaboration likelihood model (ELM), Perceived realism | Sussman & Siegal (2003)<br>Petty & Cacioppo (1986) |
| **維度 3** | **心理轉化與採用**<br>*(RQ2: Transformation)* | 擬社會互動、心理距離、解釋水平理論、認知評價、情感共鳴、刻板印象鬆動、同理心、價值認同、資訊採用 | Parasocial interaction (PSI), Psychological distance, Construal level theory (CLT), Cognitive appraisal, Affective resonance, De-stereotyping, Empathy, Value congruence, Information adoption | Horton & Wohl (1956)<br>Trope & Liberman (2010)<br>Lazarus (1991) |
| **維度 4** | **組織形象與文武關係**<br>*(RQ3: Outcomes)* | 國軍形象、軍事公關、公眾認知、組織聲譽、透明度認知、文武關係、軍事傳播、制度信任、社會支持 | Military image, Public perception of military, Armed forces reputation, Civil-military relations, Strategic military communication, Defense PR, Institutional trust, Perceived transparency | Fombrun (1996) 組織聲譽<br>Janowitz (1960) 文武關係 |
| **維度 5** | **調節與背景變項**<br>*(Moderators & Controls)* | 服役經驗（志願役/義務役/替代役/未服役）、性別差異、世代差異（Z世代）、既有軍事刻板印象、全民國防意識 | Military service experience (Active/Veteran/Civilian), Gender differences, Generation Z, Prior stereotypes, National defense awareness, Political ideology | 控制變項與組別調節檢定 (PROCESS Model 1/4/7) |

---

## 四、 資料庫檢索策略與布林運算式（Search Strings）

### 1. 英文 SSCI / Scopus 資料庫檢索式

#### 檢索式 A：微網誌敘事、真實性與資訊採用（RQ1 & RQ2 核心）
```text
("Threads" OR "microblogging" OR "social media") 
AND ("authenticity" OR "source credibility" OR "grassroots narrative" OR "everyday storytelling" OR "unfiltered") 
AND ("information adoption" OR "perceived usefulness" OR "IAM" OR "elaboration likelihood" OR "parasocial interaction")
```

#### 檢索式 B：社群媒體、軍事形象與公眾信任（RQ3 核心）
```text
("military image" OR "public perception of military" OR "armed forces reputation" OR "civil-military relations" OR "military transparency") 
AND ("social media" OR "microblogging" OR "grassroots" OR "everyday militarism" OR "public trust")
```

---

### 2. 中文核心資料庫檢索式（華藝線上圖書館 / 臺灣博碩士論文知識加值系統）

#### 檢索式 A：社群媒體敘事特性與資訊有用性/採用（RQ1 & RQ2）
```text
("Threads" OR "社群媒體" OR "微網誌") AND ("真實性" OR "來源可信度" OR "草根敘事" OR "自我揭露") AND ("資訊有用性" OR "資訊採用" OR "擬社會互動")
```

#### 檢索式 B：國軍形象、軍事傳播與公眾信任（RQ3）
```text
("國軍形象" OR "軍事傳播" OR "軍民關係" OR "國防公關" OR "軍事聲譽") AND ("社群媒體" OR "透明度" OR "公眾認知" OR "制度信任")
```

---

## 五、 計畫書 Chapter 2 文獻探討佈局建議

1. **2.1 新型態社群微網誌與去中心化敘事特性**
   * Threads 平台生態與演算法擴散特徵
   * 基層官兵之非官方自我揭露與日常化軍事敘事（Everyday Militarism）
2. **2.2 資訊採用模型（IAM）與內容真實性認知（對應 RQ1）**
   * 論點品質：內容真實性（Authenticity）與生活真誠感
   * 周邊線索：來源可信度（Source Credibility）與親身經歷感
   * 資訊有用性（Perceived Usefulness）之形成機制
3. **2.3 閱聽人心理轉化與社群資訊採用行為（對應 RQ2）**
   * 擬社會互動（PSI）與心理距離縮短（CLT 理論）
   * 刻板印象破除（De-stereotyping）與情感共鳴
   * 資訊採用（Information Adoption）之意向與行動
4. **2.4 資訊採用對組織聲譽與國軍形象之溢出效果（對應 RQ3）**
   * 組織聲譽與透明度感知
   * 由個體發聲到體制認同之文武信任重構
   * 服役經驗與性別之調節角色（Moderating Role of Service Status & Gender）
