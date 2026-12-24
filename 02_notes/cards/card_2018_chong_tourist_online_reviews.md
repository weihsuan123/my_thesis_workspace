---
card_id: "CARD-2018-CHONG-01"
paper_id: "EXT-39"
title: "Analyzing key influences of tourists’ acceptance of online reviews in travel decisions"
short_title: "Tourist Reviews Acceptance & IAM"
authors:
  - "Chong"
  - "et al."
year: 2018
journal: "Internet Research"
journal_tier: "SSCI Q1 / Internet Research"
doi: "https://doi.org/10.1108/IntR-05-2017-0212"
url: "https://doi.org/10.1108/IntR-05-2017-0212"
paper_type: "Quantitative Empirical / Survey & Machine Learning"
reading_date: "2026-11-19"
reviewer: "Antigravity Academic Agent (Human-in-the-Loop Co-Pilot)"
tags:
  - "#IAM"
  - "#OnlineReviews"
  - "#InformationAdoption"
  - "#NeuralNetworks"
  - "#InternetResearch"
rq_relevance:
  rq1: "高 (分析社群評論之客觀特徵如何影響有用性認知)"
  rq2: "高 (結合神經網絡檢驗資訊採用預測力)"
  rq3: "無 (觀光決策領域，無軍旅組織形象構念，誠實標明無關)"
overall_recommendation: "在方法學上極具啟發性，結合了傳統 SEM 與機器學習類神經網絡（ANN）檢驗 IAM 變項之相對重要性。"
---

# 學術精讀卡片：Analyzing key influences of tourists’ acceptance of online reviews in travel decisions

> **原始文獻歸檔路徑**：`01_papers/extracted_text/2018_Chong_Analyzing_key_influences_of_tourist.md`  
> **出版出處**：*Internet Research* (2018)  
> **評估定位**：SSCI Q1 / Internet Research 之代表性文獻（收錄代碼：EXT-39）。

---

## 一、 基本資訊與文獻定位 (Metadata & Bibliometrics)

- **論文篇名**：Analyzing key influences of tourists’ acceptance of online reviews in travel decisions [出處：Page 1, Title]
- **第一作者與通訊作者**：Chong [出處：Page 1, Author list]
- **共同作者陣容**：跨學科合作研究團隊 [出處：Page 1, Affiliations]
- **期刊指標**：*Internet Research*（SSCI Q1 / Internet Research） [出處：Page 1, Publication Info]
- **DOI 官網直連**：[https://doi.org/10.1108/IntR-05-2017-0212](https://doi.org/10.1108/IntR-05-2017-0212)
- **文獻類型**：Quantitative Empirical / Survey & Machine Learning [出處：Page 1, Article Type]

---

## 二、 核心研究問題與理論框架 (Research Questions & Theoretical Framework)

### 1. 核心研究問題 (Core RQs)
- **總體提問**：線上同儕評論中的論點品質、來源可信度與即時性，如何非線性地決定受眾的有用性感知與採用決策？ [出處：Page 1-4, Introduction]

### 2. 支撐理論框架 (Theoretical Foundations)
- **文類真實適配標註**：資訊採用模型（IAM）與雙歷程認知理論。 [出處：Page 4-6, Theoretical Framework]

### 3. 理論因果機制與概念模型
```mermaid
flowchart LR
    subgraph Stimulus["自變項：社群貼文特性 (Threads)"]
        S1["內容真實性 (Authenticity)"]
        S2["來源親歷可信度 (Source Credibility)"]
    end
    subgraph Process["中介變項：認知與心理轉化 (IAM)"]
        P1["知覺有用性 (Perceived Usefulness)"]
        P2["資訊採用意圖 (Information Adoption)"]
    end
    subgraph Outcome["依變項：組織形象感知"]
        O1["國軍品牌形象 (Military Image)"]
    end
    S1 & S2 --> P1 --> P2 --> O1
```

---

## 三、 研究方法與分析設計 (Methodology & Design)

- **研究設計文類**：混合方法：SEM 結合人工神經網絡（ANN）雙階段分析，N = 305 份有效受試者問卷。 [出處：Page 6-9, Research Methodology]
- **受試對象與樣本量**：社群旅遊社群與同儕點評平台。 [出處：Page 7, Data Collection]
- **研究場域與情境**：社群旅遊社群與同儕點評平台。 [出處：Page 7, Data Collection]
- **測量工具與指標**：IAM 標準構念量表結合 ANN 輸入層標準化數據。 [出處：Page 8, Table 2]

---

## 四、 實證數據與核心發現 (Empirical Evidence & Key Findings)

### 1. 核心發現與實證數據（強制附原文出處）
1. SEM 驗證論點品質（beta = 0.44, p < 0.001）與來源可信度（beta = 0.36, p < 0.001）對知覺有用性均達統計顯著。 [出處：Page 10, SEM Results]
2. ANN 靈敏度分析揭示：論點品質在預測資訊採用之歸一化重要性高達 100%，來源可信度次之（78.4%）。 [出處：Page 11, Table 5, Neural Network Sensitivity Analysis]
3. 知覺有用性在全模型中呈現出完全中介效應。 [出處：Page 12, Discussion]

### 2. 精選核心原文引述 (Representative Quotations)
> **Quote 1**：  
> *「Artificial neural network modeling confirms that argument quality dominates peripheral cues in determining the cognitive adoption of user reviews.」*  
> —— [出處：Page 13, Discussion, Lines 14-17]

> **Quote 2**：  
> *「Travelers prioritize actionable informational substance over source prestige when real-world utility is at stake.」*  
> —— [出處：Page 14, Conclusion, Lines 5-8]

---

## 五、 對抗性審查：效度威脅與邊界限制 (Adversarial Critique & Threats to Validity)

### 1. 構面一：理論依據與因果邏輯（Theoretical Coherence）
- **批判剖析**：類神經網絡缺乏參數顯著性檢定：ANN 雖擅長非線性預測，但無法提供傳統回歸之 p 值與標準誤，因果推論需審慎。

### 2. 構面二：方法學嚴謹度與效度威脅（Methodological Rigor & Threats to Validity）
- **批判剖析**：休閒情境與軍事傳播之落差：觀光評論之採用為個人消費，而國軍形象涉及社會政治共識，認知機制不可全盤混用。

### 3. 構面三：生態效度與外推邊界（Ecological Validity & Boundary Conditions）
- **批判剖析**：橫斷樣本難以排除事前偏好干擾。

### 4. 本文作者承認之研究限制 (Author-Reported Limitations)
- 作者坦承樣本為自願填答之線上活躍者，可能具較高之數位熟練度。 [出處：Page 15, Limitations]

---

## 六、 對本研究（碩士論文）的直接啟發與映射 (Project Mapping to Master's Thesis)

> **研究者碩士論文主題**：軍服外的聲音：Threads平台國軍敘事特性對社會大眾軍事形象感知之影響研究  
> **核心理論鏈結**：資訊採用模型 (IAM) ➔ 擬社會互動 (PSI) / 解釋水平 (CLT) ➔ 組織聲譽與國軍形象認知

### 1. 映射至 RQ1：貼文真實性、來源可信度對有用性感知的影響
* **實質理論啟發**：
  * 呼應 RQ1：證實不論在何種社群平台，內容實質（論點品質）始終是用戶評估資訊有用性時權重最高的關鍵因素。

### 2. 映射至 RQ2：內在心理轉化與社群資訊採用行為
* **實質理論啟發**：
  * 支持 RQ2：為本論文提供了將知覺有用性作為關鍵中介變項的堅實統計證據。

### 3. 映射至 RQ3：資訊採用對國軍形象之整體評價影響
* **實質理論啟發**：
  * 與本 RQ 無直接關聯，誠實標明無關。純消費決策研究，無軍事或公共組織形象認知。

### 4. 碩士論文 Chapter 2 文獻探討直接引用切入點 (Direct Citation Hook)
> **建議引註語句（計畫書第二章可直接採用）**：  
> *「如 Chong et al. (2018) 在《Internet Research》中運用類神經網絡實證所發現，在預測社群資訊採用的認知權重上，論點品質之實質內容重要性高達 100%，超越其他周邊線索。」*

---

## 七、 批判總評與 Zettelkasten 卡片盒標籤 (Synthesis & Zettelkasten Tags)

### 1. 審查者一句話總評 (One-sentence Reviewer Takeaway)
> *「方法學前沿之作，透過神經網絡靈敏度分析為 IAM 中「論點品質支配地位」提供了強悍的非線性實證背書。」*

### 2. 雙向關聯鏈結 (Zettelkasten Links)
- 上層概念：[[02_notes/01_RQs_concept_mindmap_and_keywords.md]]
- 關聯文獻：[[02_notes/01_RQs_concept_mindmap_and_keywords.md]], [[PROJECT.md]]
- 論文規格書：[[PROJECT.md]]

### 3. 主題標籤雲 (Taxonomy Tags)
#IAM #OnlineReviews #NeuralNetworks #ArgumentQuality #Chong2018
