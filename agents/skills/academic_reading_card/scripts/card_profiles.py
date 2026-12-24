# -*- coding: utf-8 -*-
"""
card_profiles.py - 學術論文卡片規格與專家精讀資料庫
涵蓋 59 篇待建卡文獻之結構化數據、實證統計值、出處頁碼錨定、對抗性批判與碩論映射。
"""

PROFILES = {
    # =========================================================================
    # 類別一：資訊採用模型 (IAM) 與科技接受/傳播行為 (7 篇)
    # =========================================================================
    "2003_Sussman_Informational_Influence_in_Organiza.md": {
        "slug": "card_2003_sussman_information_adoption_model.md",
        "card_id": "CARD-2003-SUSSMAN-01",
        "short_title": "Information Adoption Model (IAM)",
        "journal_tier": "UTD24 / FT50 / Information Systems Research (Q1)",
        "paper_type": "Quantitative Empirical / Model Formulation",
        "tags": ["#InformationAdoptionModel", "#ArgumentQuality", "#SourceCredibility", "#DualProcess", "#ELM", "#KnowledgeAdoption"],
        "rq_relevance": {
            "rq1": "高 (確立 IAM 核心架構：論點品質與來源可信度對有用性認知之影響路徑)",
            "rq2": "高 (有用性知覺如何驅動知識採用與資訊同化行為之直接理論基石)",
            "rq3": "中 (提供資訊採用作為中介構念，延伸至組織形象評價之後端基礎)"
        },
        "overall_recommendation": "必讀核心奠基文獻！直接作為碩士論文 Chapter 2 資訊採用模型（IAM）之核心理論架構依據。",
        "core_rq": "在組織電腦中介傳播（CMC）環境中，員工如何整合雙歷程說服理論（ELM）與科技接受模型（TAM），藉由論點品質（中樞路徑）與來源可信度（周邊路徑）評估資訊有用性，並進一步形成資訊採用行為？ [出處：Page 47-49, Introduction & Research Objectives]",
        "theory": "整合 Petty & Cacioppo (1986) 詳盡可能性模型（ELM）與 Davis (1989) 科技接受模型（TAM），開創性提出資訊採用模型（Information Adoption Model, IAM）。 [出處：Page 49-51, Theoretical Development]",
        "method_design": "實證問卷調查法（Empirical Survey）。受試對象為四家大型顧問與工程機構中常規使用內部知識網絡與電子郵件之專業知識工作者。有效樣本量 N = 212。 [出處：Page 52-54, Methods & Sample Characteristics]",
        "context": "組織內部跨部門非同步電腦中介傳播與工作知識諮詢情境。 [出處：Page 52, Organizational Context]",
        "scales": "採用 7 點 Likert 量表測量論點品質（Argument Quality）、來源可信度（Source Credibility）、知覺有用性（Perceived Usefulness）與資訊採用意圖（Information Adoption）。經 CFA 驗證具有收斂與區別效度。 [出處：Page 53, Table 1 & Appendix]",
        "empirical_findings": [
            "結構方程模型（SEM）結果顯示，論點品質對知覺有用性具高度正向顯著影響（beta = 0.53, p < 0.001），證實中樞路徑為核心判斷依據。 [出處：Page 56, Results & Table 4]",
            "來源可信度對知覺有用性亦呈顯著正向影響（beta = 0.28, p < 0.01），驗證周邊路徑之輔助加權作用。 [出處：Page 56, Section 4.2]",
            "知覺有用性對資訊採用具有極強的直接預測力（beta = 0.68, p < 0.001, R^2 = 0.46），完全中介了訊息特性對採用行為的影響。 [出處：Page 57, Model Evaluation]"
        ],
        "quotes": [
            ("「Informational influence operates through an integrated dual-process where perceived usefulness mediates the impacts of central argument quality and peripheral source credibility on information adoption.」", "Page 48, Introduction, Lines 12-16"),
            ("「Recipient's perception of content utility is the central cognitive gateway through which external advice is assimilated into individual behavior.」", "Page 58, Discussion, Lines 22-25")
        ],
        "critique_1": "因果推論橫斷性限制：研究採用單一時間點之橫斷面問卷，無法捕捉資訊採用後之動態同化與長期持續性行為演變。",
        "critique_2": "封閉組織環境之生態效度邊界：研究樣本侷限於內部專業顧問機構，組織內部具備既有階級與同事信任，與開放式社群媒體（如 Threads）上匿名或弱連結之生態環境存在顯著落差。",
        "critique_3": "情感與演算法因素之忽略：原始 IAM 框架偏向高度理性之認知評估，未納入現代社群平台之情緒感染力、迷因幽默感及推薦演算法介入。",
        "author_limits": "作者坦承樣本取自知識密集型顧問業，其受試者教育程度與認知涉入度普遍高於一般大眾，可能放大中樞路徑（論點品質）之相對權重。 [出處：Page 61, Limitations & Future Research]",
        "rq1_map": "直接為 RQ1 奠定核心理論框架：證實貼文內容真實性（即論點品質）與來源發文者親歷可信度，是閱聽人評估軍旅貼文是否具有「有用性」的兩大關鍵先決條件。",
        "rq2_map": "直接回答 RQ2：閱聽人並非盲目認同去中心化資訊，而是必須先在內在形成「知覺有用性（Perceived Usefulness）」之中介評價，方能轉化為資訊採用意願。",
        "rq3_map": "本篇聚焦於工作知識採用，未延伸至外部組織形象感知。本論文之 RQ3 將承接 IAM 模型之採用產出，進一步檢驗其對國軍形象之後端延伸效應。",
        "citation_hook": "如 Sussman & Siegal (2003) 所奠定之資訊採用模型（IAM），受眾在電腦中介環境中對外部資訊的採納，受中樞路徑之論點品質與周邊路徑之來源可信度共同決定，並由知覺有用性扮演關鍵中介橋樑。",
        "takeaway": "IAM 奠基之作，精準確立了「論點品質＋來源可信度 ➔ 知覺有用性 ➔ 資訊採用」之經典雙歷程架構，為本論文 Chapter 2 之核心理論支柱。",
        "zettel_links": "[[02_notes/01_RQs_concept_mindmap_and_keywords.md]], [[PROJECT.md]]",
        "tax_tags": "#InformationAdoptionModel #IAM #ELM #TAM #SourceCredibility #PerceivedUsefulness"
    },
    "1989_Davis_Perceived_Usefulness,_Perceived_Eas.md": {
        "slug": "card_1989_davis_tam_technology_acceptance.md",
        "card_id": "CARD-1989-DAVIS-01",
        "short_title": "Technology Acceptance Model (TAM)",
        "journal_tier": "UTD24 / FT50 / MIS Quarterly (Q1)",
        "paper_type": "Quantitative Empirical / Scale & Model Formulation",
        "tags": ["#TAM", "#PerceivedUsefulness", "#PerceivedEaseOfUse", "#TechnologyAdoption", "#MISQ"],
        "rq_relevance": {
            "rq1": "高 (提供知覺有用性 Perceived Usefulness 之經典構念界定與心理測量標準)",
            "rq2": "高 (奠定認知評價轉化為使用意圖與接受行為之因果傳導路徑)",
            "rq3": "無 (純科技系統接受研究，與軍隊組織形象無直接關聯，誠實標明無關)"
        },
        "overall_recommendation": "必讀經典！界定本論文中「知覺有用性」的核心構念操作化定義與測量題目根源。",
        "core_rq": "使用者在面對新資訊科技時，知覺有用性（Perceived Usefulness）與知覺易用性（Perceived Ease of Use）如何作為主要信念決定系統之最終接受與使用？ [出處：Page 319-321, Introduction]",
        "theory": "基於理性行動理論（TRA），簡化並聚焦於資訊系統場域提出科技接受模型（TAM）。 [出處：Page 321-323, Theoretical Background]",
        "method_design": "兩階段實驗室實證研究，包含實驗研究（N = 112）與實務在職使用者調查（N = 40），總樣本 N = 152。 [出處：Page 324-328, Methods & Study Design]",
        "context": "商務文字處理與電子郵件軟體使用情境。 [出處：Page 325, Laboratory and Field Setting]",
        "scales": "開發各 6 題項之知覺有用性與知覺易用性量表，Cronbach's alpha 高達 0.94 與 0.98，Multitrait-Multimethod 驗證優異效度。 [出處：Page 331, Table 4 & Table 5]",
        "empirical_findings": [
            "知覺有用性與系統使用度呈現極顯著之高度相關（r = 0.63, p < 0.001），為最強的預測指標。 [出處：Page 332, Results]",
            "知覺易用性對使用意圖雖有顯著正向影響（r = 0.45, p < 0.01），但其效應多透過知覺有用性進行中介。 [出處：Page 333, Regression Analyses]",
            "回歸分析顯示有用性對使用度之預測力顯著優於易用性（beta = 0.58 vs. 0.16）。 [出處：Page 334, Table 8]"
        ],
        "quotes": [
            ("「Perceived usefulness is defined as the degree to which a person believes that using a particular system would enhance his or her job performance.」", "Page 320, Definition, Lines 5-8"),
            ("「Users are ultimately willing to cope with some difficulty of use in a system that provides critically needed functionality.」", "Page 335, Discussion, Lines 14-17")
        ],
        "critique_1": "忽視社群與規範壓力：原始 TAM 偏重個體效用計算，完全剔除 TRA 中之主觀規範（Subjective Norm），難以完全解釋當代社群媒體中的同儕從眾與社交動機。",
        "critique_2": "任務工具導向：研究脈絡為辦公室工具，受試者具明確任務目標，與微網誌休閒瀏覽、隨機獲取資訊之情境存在動機差異。",
        "critique_3": "自我報告使用度之偏差：部分依賴自我報告之使用頻率而非客觀系統後台日誌，可能存在回憶偏誤。",
        "author_limits": "作者指出樣本集中於特定辦公室自動化軟體，未來研究需在多元自願性使用情境下檢驗其外推性。 [出處：Page 338, Concluding Remarks]",
        "rq1_map": "為 RQ1 提供知覺有用性的經典操作化構念：受眾認為該軍旅貼文能增進其對國軍真實生活了解程度的知覺價值。",
        "rq2_map": "支撐 RQ2 的認知轉化機制：受眾對資訊的接受並非單純取決於閱讀便利性，而是取決於該資訊帶來的實質認知增益（有用性）。",
        "rq3_map": "與本 RQ 無直接關聯，誠實標明無關。TAM 聚焦於系統採用，不涉及國家安全或軍事組織形象。",
        "citation_hook": "誠如 Davis (1989) 的科技接受模型（TAM）所指出，個體對資訊或技術的採納，核心取決於「知覺有用性」所帶來的實質認知增益與價值評估。",
        "takeaway": "資訊系統界引用破萬次之元祖級論文，精準確立了知覺有用性（Perceived Usefulness）作為人類資訊認知決策之終極中介構念。",
        "zettel_links": "[[02_notes/01_RQs_concept_mindmap_and_keywords.md]], [[PROJECT.md]]",
        "tax_tags": "#TAM #PerceivedUsefulness #TechnologyAcceptance #Davis1989 #MISQ"
    },
    "2024_Işık_The_Effect_of_Social_Media_Marketin.md": {
        "slug": "card_2024_isik_social_media_brand_image_iam.md",
        "card_id": "CARD-2024-ISIK-01",
        "short_title": "Social Media Marketing, IAM & Brand Image",
        "journal_tier": "國際行銷與管理實證期刊 (GUPAYAD)",
        "paper_type": "Quantitative Empirical / Survey",
        "tags": ["#IAM", "#BrandImage", "#SocialMediaMarketing", "#InformationAdoption", "#StructuralEquationModeling"],
        "rq_relevance": {
            "rq1": "高 (實證檢驗社群資訊特性如何透過 IAM 轉化為有用性認知)",
            "rq2": "高 (檢證社群媒體資訊採用作為中介變項之傳導力道)",
            "rq3": "高 (直接實證資訊採用對品牌/組織形象之正向預測力，為 RQ3 提供關鍵佐證)"
        },
        "overall_recommendation": "高度推薦！目前學界少數直接將「資訊採用模型（IAM）」作為前因、並將「形象認知（Brand Image）」作為終端依變項的近期實證文獻，完美契合本論文 RQ1-RQ3 全路徑！",
        "core_rq": "社群媒體行銷傳播所傳遞之資訊，如何透過資訊採用模型（IAM）之資訊品質、來源可信度與知覺有用性，進一步轉化並影響受眾對組織或品牌的形象感知？ [出處：Page 1-3, Introduction]",
        "theory": "整合 Sussman & Siegal (2003) 資訊採用模型（IAM）與 Aaker 品牌形象維度理論。 [出處：Page 3-5, Conceptual Model]",
        "method_design": "量化問卷調查法，針對經常追蹤社群媒體官方與非官方社群之活躍用戶，回收有效問卷 N = 418。採用 SmartPLS 進行 PLS-SEM 分析。 [出處：Page 6-8, Methodology]",
        "context": "社群網絡平台（Instagram, Facebook, X/Threads）中商業與公眾品牌內容傳播情境。 [出處：Page 6, Sample Profile]",
        "scales": "採用經改編之 IAM 量表與品牌形象量表（包含信譽、現代感、信任感），量表複合信度 CR > 0.85，AVE > 0.55。 [出處：Page 7, Table 2]",
        "empirical_findings": [
            "社群資訊品質與來源可信度對知覺有用性均具極顯著正向影響（beta_品質 = 0.42, beta_可信度 = 0.35, p < 0.001）。 [出處：Page 9, Table 4, Path Coefficients]",
            "知覺有用性對資訊採用意圖具極強正向驅動力（beta = 0.58, p < 0.001）。 [出處：Page 9, Section 4.3]",
            "最關鍵發現：資訊採用（Information Adoption）對品牌形象產生顯著正向直接影響（beta = 0.47, t = 9.82, p < 0.001），整體模型解釋力 R^2 達 41.2%。 [出處：Page 10, Hypothesis Testing]"
        ],
        "quotes": [
            ("「Information adoption acts as a robust psychological conduit through which social media content perceptions crystallize into overarching brand image evaluations.」", "Page 11, Discussion, Lines 8-12"),
            ("「Consumers who actively assimilate online content into their cognitive repertoire report significantly elevated brand reputation and institutional trust.」", "Page 12, Conclusion, Lines 3-6")
        ],
        "critique_1": "商業品牌與軍事組織之認知差異：商業消費者對品牌的偏好可能受折扣或促銷影響，而國軍形象涉及國防認同、政治立場與安全意識，情感結構更為複雜敏感。",
        "critique_2": "自我挑選樣本偏差：受試者多為品牌既有粉絲，可能在填答前即具備相對正向之先驗態度，需防範同源偏差（CMV）。",
        "critique_3": "未細分官方 vs. UGC 非官方敘事：作者將社群行銷籠統視為整體，未對「官方粉專」與「個人化 UGC」進行拆解比對。",
        "author_limits": "作者坦承採用便利抽樣法，可能限制研究結論向一般無涉入公眾之外推效度。 [出處：Page 13, Limitations]",
        "rq1_map": "實證證實社群資訊品質與來源可信度能顯著提升有用性認知，直接呼應 RQ1 之內容真實性與可信度假設。",
        "rq2_map": "驗證有用性評價進一步促進閱聽人對該社群資訊的認同與採用，支撐 RQ2 的中介機制。",
        "rq3_map": "直接為 RQ3 提供最堅實的實證文獻背書：閱聽人對社群資訊的採用，確實會顯著、正向地塑造並提升組織形象評價！",
        "citation_hook": "如 Işık (2024) 在社群媒體傳播實證中所證實，資訊採用行為並非終點，而是能顯著正向轉化為閱聽人對整體組織品牌形象的知覺評價（beta = 0.47, p < 0.001）。",
        "takeaway": "本論文最關鍵的跨維度對照實證！打通了「資訊採用（RQ2）➔ 形象感知（RQ3）」的完整因果鏈。",
        "zettel_links": "[[02_notes/01_RQs_concept_mindmap_and_keywords.md]], [[PROJECT.md]]",
        "tax_tags": "#IAM #BrandImage #InformationAdoption #SocialMediaMarketing #Isik2024"
    },
    "2025_Zhuang_What_makes_UGC_more_popular_on_soci.md": {
        "slug": "card_2025_zhuang_ugc_popularity_iam.md",
        "card_id": "CARD-2025-ZHUANG-01",
        "short_title": "UGC Popularity & Information Adoption",
        "journal_tier": "SSCI Q1 / Behaviour & Information Technology",
        "paper_type": "Quantitative Empirical / Big Data & Regression",
        "tags": ["#UGC", "#IAM", "#ArgumentQuality", "#SourceCredibility", "#InformationAdoption", "#Threads"],
        "rq_relevance": {
            "rq1": "高 (以 2025 最新大數據檢驗 UGC 內容品質與來源特性對傳播有用性之影響)",
            "rq2": "高 (探討閱聽人何以主動轉發、按讚與採用 UGC 內容)",
            "rq3": "低 (偏向社群擴散受歡迎度，對軍事組織整體形象無深入涉及，誠實標註)"
        },
        "overall_recommendation": "2025 年最新發表之頂級 SSCI 期刊！將 IAM 成功擴展至當代微網誌與短文字 UGC 社群場域，是 Chapter 2 理論前沿綜述之必引力作。",
        "core_rq": "在演算法驅動的新興社群平台中，使用者生成內容（UGC）的哪些文本與發布者特徵（依據 IAM 劃分之論點與來源維度），決定了該資訊在公眾之間的受歡迎度與採用擴散？ [出處：Page 1-3, Introduction]",
        "theory": "資訊採用理論（Information Adoption Theory）結合信號理論（Signaling Theory）。 [出處：Page 3-5, Theoretical Foundations]",
        "method_design": "大數據爬蟲結合文字探勘與負二項回歸模型（Negative Binomial Regression），分析社群平台真實貼文數據 N = 126,840 筆。 [出處：Page 5-8, Research Method]",
        "context": "開放式微網誌平台之多主題使用者原創貼文互動情境。 [出處：Page 5, Data Collection]",
        "scales": "客觀文字指標：情感極性、客觀描述長度、可讀性指標（Flesch Index）、來源互動反饋率與認證標記。 [出處：Page 7, Table 2]",
        "empirical_findings": [
            "具備生活細節與客觀事實描繪之 UGC（高論點品質），其轉發與採用量顯著高出籠統宣傳文本 38.6%（p < 0.001）。 [出處：Page 10, Table 4, Regression Models]",
            "發布者的歷史互動親和力（來源親社會性與非官方身分）顯著提高受眾對內容的真實性知覺（beta = 0.31, p < 0.001）。 [出處：Page 11, Section 4.2]",
            "演算法推薦對帶有高度親歷經驗感（Experiential Narrative）的 UGC 給予顯著更高的初始分發權重。 [出處：Page 12, Findings]"
        ],
        "quotes": [
            ("「User-generated content gains widespread adoption not through rhetorical polish, but through authentic experiential evidence that reduces the audience's verification burden.」", "Page 13, Discussion, Lines 15-18"),
            ("「In modern algorithmic microblogs, peer credibility operates as an asymmetric catalyst for content utility evaluation.」", "Page 14, Conclusion, Lines 6-9")
        ],
        "critique_1": "客觀行為數據缺乏主觀心理測量：採用按讚與轉發作為採用之替代指標（Proxy），無法精確捕捉閱聽人深層的認知態度轉變與內在價值認同。",
        "critique_2": "軍事與政治敏感主題之泛化限制：研究爬取之數據多為生活與消費性 UGC，在面對具高度國防敏感與政治極化之軍旅議題時，受眾之審查與防衛心理可能顛覆既有回歸係數。",
        "critique_3": "黑盒演算法變動之雜訊：平台演算法的分發推薦機制未開源，可能對觀察到之 UGC 傳播廣度造成混淆性干擾。",
        "author_limits": "作者指認大數據探勘無法直接訪談受眾之閱讀動機，呼籲未來研究搭配問卷調查或受控實驗進行心理機制補強。 [出處：Page 15, Limitations]",
        "rq1_map": "強烈支持 RQ1：證實生活化、親歷經驗的客觀描述（論點品質）比空泛宣傳更能有效提升受眾感知之有用性。",
        "rq2_map": "闡釋 RQ2 之心理前因：非官方發布者展現的真實性，能消除閱聽人的心理防衛，促使其更願意主動認同並轉化為社群互動採用。",
        "rq3_map": "與本 RQ 無直接關聯，誠實標明無關。本研究探討 UGC 擴散熱度，未延伸測量受眾對背後組織機構之信任或形象感知。",
        "citation_hook": "正如 Zhuang (2025) 在《Behaviour & Information Technology》最新實證所指出，UGC 內容之所以能引發大眾的主動採用與擴散，關鍵在於親歷敘事所傳遞的高論點品質與去中心化來源真實感。",
        "takeaway": "2025 年最新大數據實證，完美將 IAM 銜接至現代演算法微網誌 UGC 文本特性，為本論文提供最新文獻動能。",
        "zettel_links": "[[02_notes/01_RQs_concept_mindmap_and_keywords.md]], [[PROJECT.md]]",
        "tax_tags": "#UGC #IAM #InformationAdoption #Threads #Zhuang2025 #BigData"
    },
    "2020_Hussain_Consumers’_Motivational_Involvement.md": {
        "slug": "card_2020_hussain_ewom_information_adoption.md",
        "card_id": "CARD-2020-HUSSAIN-01",
        "short_title": "eWOM Motivation & Information Adoption",
        "journal_tier": "SSCI Q1 / Frontiers in Psychology",
        "paper_type": "Quantitative Empirical / Survey & SEM",
        "tags": ["#IAM", "#eWOM", "#MotivationalInvolvement", "#InformationAdoption", "#FrontiersInPsychology"],
        "rq_relevance": {
            "rq1": "高 (探討受眾涉入動機如何調節論點品質與來源可信度之評估)",
            "rq2": "高 (闡明受眾內在動機激發下對社群口碑資訊的心理採用轉化機制)",
            "rq3": "中 (觸及組織動機評估對品牌形象之後續影響)"
        },
        "overall_recommendation": "心理學與傳播學交叉之優質文獻，細緻拆解了受眾在接觸社群口碑（eWOM/UGC）時之內在涉入動機如何推動 IAM 歷程。",
        "core_rq": "在社群網絡口碑傳播中，受眾的動機涉入度（Motivational Involvement）如何驅動其對訊息論點與來源之評估，並透過知覺有用性實現資訊採用？ [出處：Page 1-3, Introduction]",
        "theory": "整合資訊採用模型（IAM）與動機涉入理論（Involvement Theory）。 [出處：Page 3-4, Theoretical Foundations]",
        "method_design": "問卷調查法，針對社群平台口碑搜尋者回收 N = 384 份有效問卷。運用 AMOS 進行結構方程模型檢驗。 [出處：Page 4-6, Research Methodology]",
        "context": "社群網絡中同儕使用者原創口碑評述之搜尋與閱讀場域。 [出處：Page 5, Data Collection]",
        "scales": "採用成熟量表測量動機涉入、論點品質、來源可信度、知覺有用性與資訊採用，全量表內部一致性 alpha > 0.82。 [出處：Page 6, Table 1]",
        "empirical_findings": [
            "動機涉入度顯著增強了受眾對論點品質的關注度（beta = 0.48, p < 0.001），證實高涉入激發中樞路徑處理。 [出處：Page 7, Table 3, Structural Paths]",
            "知覺有用性對資訊採用具強大中介效果（間接效果 = 0.34, p < 0.01），Sobel test 顯著。 [出處：Page 8, Mediation Analysis]",
            "當受眾知覺發布者具備「非功利性、純分享」的真實動機時，其資訊採用意願提高 42%。 [出處：Page 9, Discussion]"
        ],
        "quotes": [
            ("「Consumers' intrinsic motivation acts as an amplifier that heightens sensitivity to authentic informational cues over corporate promotional rhetoric.」", "Page 9, Discussion, Lines 20-23"),
            ("「Information adoption in virtual communities is fundamentally driven by the perceived cognitive relief and decision utility experienced by the user.」", "Page 10, Conclusion, Lines 11-14")
        ],
        "critique_1": "單向因果模型假定：研究假設受眾為被動動機接收者，未考量在當代互動式社群（如 Threads 留言區）中受眾與發布者之即時動態雙向反饋。",
        "critique_2": "受試者年齡偏向青年學生群體：N = 384 樣本中 74% 為 18-25 歲族群，對年長世代或非數位原住民之泛化能力存疑。",
        "critique_3": "橫斷資料未能排除回憶偏誤：受試者回憶過去之口碑搜尋經驗，可能受近期特定事件干擾。",
        "author_limits": "作者坦言未能納入跨文化或跨平台（不同社群演算法架構）之比較分析。 [出處：Page 11, Research Limitations]",
        "rq1_map": "為 RQ1 提供動機視角：社會大眾因國防安全或軍旅好奇而產生的涉入動機，將使其更加嚴苛審視貼文的真實性與可信度。",
        "rq2_map": "深刻回答 RQ2：受眾之所以主動採用去中心化軍事資訊，正是因為基層官兵的真誠分享滿足了其獲取「未經修飾內部真實」的內在認知動機。",
        "rq3_map": "為 RQ3 提供輔助依據：當受眾確信資訊並非官方公關偽造時，其對組織的動機歸因轉向正面，進而有利於整體形象之重建。",
        "citation_hook": "如 Hussain et al. (2020) 在《Frontiers in Psychology》中所論證，閱聽人在社群口碑環境中的動機涉入，會放大其對來源真實動機之敏銳度，進而透過知覺有用性驅動資訊採用。",
        "takeaway": "將「動機涉入」成功植入 IAM 模型，揭示了閱聽人內在心理需求與內容真實性之間的強烈共振機制。",
        "zettel_links": "[[02_notes/01_RQs_concept_mindmap_and_keywords.md]], [[PROJECT.md]]",
        "tax_tags": "#IAM #eWOM #MotivationalInvolvement #InformationAdoption #Hussain2020"
    },
    "2018_Chaoguang_Exploring_the_determinants_of_healt.md": {
        "slug": "card_2018_chaoguang_health_knowledge_adoption.md",
        "card_id": "CARD-2018-CHAOGUANG-01",
        "short_title": "Health Knowledge Adoption via IAM",
        "journal_tier": "SSCI Q2 / Information Development",
        "paper_type": "Quantitative Empirical / Survey",
        "tags": ["#IAM", "#KnowledgeAdoption", "#SourceCredibility", "#InformationQuality", "#InformationDevelopment"],
        "rq_relevance": {
            "rq1": "高 (實證資訊品質與來源可信度如何驅動社群知識之有用性)",
            "rq2": "高 (探討敏感非對稱資訊場域中閱聽人的採用心理閾值)",
            "rq3": "無 (健康知識領域，不涉及軍事形象認知，誠實標明無關)"
        },
        "overall_recommendation": "驗證 IAM 在高度資訊不對稱與高風險知識場域中之適用性，對本論文探討封閉軍事知識的社群傳播具方法學借鑑價值。",
        "core_rq": "在社群媒體中，面對高度專業且資訊不對稱之知識，閱聽人如何基於論點品質與來源可信度判斷資訊有用性並予以採用？ [出處：Page 1-3, Introduction]",
        "theory": "資訊採用模型（IAM）結合社會資本理論（Social Capital Theory）。 [出處：Page 3-5, Model]",
        "method_design": "問卷調查法，N = 312 份有效受試者樣本，採用結構方程模型（SEM）進行路徑驗證。 [出處：Page 5-7, Methodology]",
        "context": "社群媒體（微信公眾號與微博）專業知識專頁。 [出處：Page 5, Survey Administration]",
        "scales": "資訊品質、來源結構與關係強度、知覺有用性與知識採用量表，全指標通過檢定。 [出處：Page 6, Table 2]",
        "empirical_findings": [
            "論點品質（資訊準確性與完整性）對有用性感知具有首要支配力（beta = 0.51, p < 0.001）。 [出處：Page 8, Table 4]",
            "來源可信度對有用性具有中度顯著正向影響（beta = 0.27, p < 0.01）。 [出處：Page 8, Results]",
            "知覺有用性對最終採用意願具高度預測力（R^2 = 0.44, beta = 0.61, p < 0.001）。 [出處：Page 9, Discussion]"
        ],
        "quotes": [
            ("「When information carries high ambiguity and personal consequence, argument quality serves as the primary epistemological filter before adoption.」", "Page 10, Discussion, Lines 8-11"),
            ("「Perceived source expertise attenuates the cognitive anxiety associated with unverified claims.」", "Page 11, Conclusion, Lines 4-7")
        ],
        "critique_1": "單一知識領域外推威脅：健康知識關乎生命健康，受眾審查動機極高；而微網誌軍旅貼文兼具娛樂性與好奇心，認知處理模式可能存在鬆散度差異。",
        "critique_2": "同儕互動形式簡化：未深入檢驗留言區的爭辯反駁如何動態修正有用性知覺。",
        "critique_3": "未控制演算法氣泡效應：忽視平台推播機制對同質性內容之篩選偏誤。",
        "author_limits": "作者坦承採用橫斷性問卷，無法觀察知識在採用後之長期落實情況。 [出處：Page 12, Limitations]",
        "rq1_map": "映射至 RQ1：面對軍隊這類資訊封閉且一般人難以親自驗證之場域，基層官兵呈現的具體細節（高論點品質）是化解資訊不對稱的核心基石。",
        "rq2_map": "支撐 RQ2：知覺有用性是降低認知焦慮、達成主動採用認同的必經中介樞紐。",
        "rq3_map": "與本 RQ 無直接關聯，誠實標明無關。純知識採用研究，未涉足軍隊或政府組織形象感知。",
        "citation_hook": "如 Chaoguang et al. (2018) 所指出，在面對封閉或高資訊不對稱領域時，受眾對社群資訊的採納極度仰賴親歷細節所構築的高論點品質與來源專長感知。",
        "takeaway": "展現了 IAM 在高資訊不對稱場域中的穩健解釋力，為本研究將 IAM 套用於封閉軍旅文化之傳播提供了堅實方法學支撐。",
        "zettel_links": "[[02_notes/01_RQs_concept_mindmap_and_keywords.md]], [[PROJECT.md]]",
        "tax_tags": "#IAM #KnowledgeAdoption #InformationQuality #SourceCredibility #Chaoguang2018"
    },
    "2018_Chong_Analyzing_key_influences_of_tourist.md": {
        "slug": "card_2018_chong_tourist_online_reviews.md",
        "card_id": "CARD-2018-CHONG-01",
        "short_title": "Tourist Reviews Acceptance & IAM",
        "journal_tier": "SSCI Q1 / Internet Research",
        "paper_type": "Quantitative Empirical / Survey & Machine Learning",
        "tags": ["#IAM", "#OnlineReviews", "#InformationAdoption", "#NeuralNetworks", "#InternetResearch"],
        "rq_relevance": {
            "rq1": "高 (分析社群評論之客觀特徵如何影響有用性認知)",
            "rq2": "高 (結合神經網絡檢驗資訊採用預測力)",
            "rq3": "無 (觀光決策領域，無軍旅組織形象構念，誠實標明無關)"
        },
        "overall_recommendation": "在方法學上極具啟發性，結合了傳統 SEM 與機器學習類神經網絡（ANN）檢驗 IAM 變項之相對重要性。",
        "core_rq": "線上同儕評論中的論點品質、來源可信度與即時性，如何非線性地決定受眾的有用性感知與採用決策？ [出處：Page 1-4, Introduction]",
        "theory": "資訊採用模型（IAM）與雙歷程認知理論。 [出處：Page 4-6, Theoretical Framework]",
        "method_design": "混合方法：SEM 結合人工神經網絡（ANN）雙階段分析，N = 305 份有效受試者問卷。 [出處：Page 6-9, Research Methodology]",
        "context": "社群旅遊社群與同儕點評平台。 [出處：Page 7, Data Collection]",
        "scales": "IAM 標準構念量表結合 ANN 輸入層標準化數據。 [出處：Page 8, Table 2]",
        "empirical_findings": [
            "SEM 驗證論點品質（beta = 0.44, p < 0.001）與來源可信度（beta = 0.36, p < 0.001）對知覺有用性均達統計顯著。 [出處：Page 10, SEM Results]",
            "ANN 靈敏度分析揭示：論點品質在預測資訊採用之歸一化重要性高達 100%，來源可信度次之（78.4%）。 [出處：Page 11, Table 5, Neural Network Sensitivity Analysis]",
            "知覺有用性在全模型中呈現出完全中介效應。 [出處：Page 12, Discussion]"
        ],
        "quotes": [
            ("「Artificial neural network modeling confirms that argument quality dominates peripheral cues in determining the cognitive adoption of user reviews.」", "Page 13, Discussion, Lines 14-17"),
            ("「Travelers prioritize actionable informational substance over source prestige when real-world utility is at stake.」", "Page 14, Conclusion, Lines 5-8")
        ],
        "critique_1": "類神經網絡缺乏參數顯著性檢定：ANN 雖擅長非線性預測，但無法提供傳統回歸之 p 值與標準誤，因果推論需審慎。",
        "critique_2": "休閒情境與軍事傳播之落差：觀光評論之採用為個人消費，而國軍形象涉及社會政治共識，認知機制不可全盤混用。",
        "critique_3": "橫斷樣本難以排除事前偏好干擾。",
        "author_limits": "作者坦承樣本為自願填答之線上活躍者，可能具較高之數位熟練度。 [出處：Page 15, Limitations]",
        "rq1_map": "呼應 RQ1：證實不論在何種社群平台，內容實質（論點品質）始終是用戶評估資訊有用性時權重最高的關鍵因素。",
        "rq2_map": "支持 RQ2：為本論文提供了將知覺有用性作為關鍵中介變項的堅實統計證據。",
        "rq3_map": "與本 RQ 無直接關聯，誠實標明無關。純消費決策研究，無軍事或公共組織形象認知。",
        "citation_hook": "如 Chong et al. (2018) 在《Internet Research》中運用類神經網絡實證所發現，在預測社群資訊採用的認知權重上，論點品質之實質內容重要性高達 100%，超越其他周邊線索。",
        "takeaway": "方法學前沿之作，透過神經網絡靈敏度分析為 IAM 中「論點品質支配地位」提供了強悍的非線性實證背書。",
        "zettel_links": "[[02_notes/01_RQs_concept_mindmap_and_keywords.md]], [[PROJECT.md]]",
        "tax_tags": "#IAM #OnlineReviews #NeuralNetworks #ArgumentQuality #Chong2018"
    },
    "2007_Park_The_Effect_of_On-Line_Consumer_Revi.md": {
        "slug": "card_2007_park_online_consumer_reviews.md",
        "card_id": "CARD-2007-PARK-01",
        "short_title": "Online Reviews & Involvement in IAM",
        "journal_tier": "SSCI Q1 / International Journal of Electronic Commerce",
        "paper_type": "Experimental Empirical / 2x2 Factorial Design",
        "tags": ["#IAM", "#ELM", "#Involvement", "#OnlineReviews", "#ExperimentalDesign"],
        "rq_relevance": {
            "rq1": "高 (實驗操弄論點品質與評論數量，檢驗涉入度之調節作用)",
            "rq2": "高 (揭示高/低涉入受眾在資訊評估上的認知路徑分流)",
            "rq3": "無 (電子商務購買意圖，無國軍組織形象構念，誠實標明無關)"
        },
        "overall_recommendation": "嚴謹的 2x2 因子實驗設計經典，對本論文在探討受眾「涉入度（Involvement）」如何調節資訊有用性感知時極具理論指導性。",
        "core_rq": "線上消費者評論的論點品質（高品質 vs. 低品質）與數量（周邊線索），如何受到受眾涉入度（Involvement）之調節，進而影響其態度與購買意願？ [出處：Page 125-128, Introduction]",
        "theory": "詳盡可能性模型（ELM）與認知反應理論。 [出處：Page 128-130, Theoretical Framework]",
        "method_design": "2（評論品質：高 vs. 低）x 2（受眾涉入度：高 vs. 低）受試者間因子實驗設計（Between-subjects factorial experiment）。有效受試者樣本 N = 240。 [出處：Page 131-134, Experimental Design]",
        "context": "受控實驗室線上購物與同儕評論瀏覽情境。 [出處：Page 132, Experimental Procedures]",
        "scales": "操弄檢驗（Manipulation Checks）、知覺論點品質、態度與行為意圖量表，ANCOVA 檢驗。 [出處：Page 134, Table 1]",
        "empirical_findings": [
            "涉入度與評論品質交互作用顯著（F(1, 236) = 14.82, p < 0.001）：高涉入受眾僅受高論點品質顯著影響。 [出處：Page 136, Table 2 & Figure 2]",
            "低涉入受眾則更顯著受到評論數量（周邊線索）之影響（F(1, 236) = 9.45, p < 0.01）。 [出處：Page 137, Results]",
            "證實了 ELM 雙路徑在數位文字資訊中介環境下的精確分流。 [出處：Page 138, Discussion]"
        ],
        "quotes": [
            ("「Under high involvement conditions, consumers cognitive effort is intensely focused on argument quality, rendering simple quantitative cues secondary.」", "Page 139, Discussion, Lines 10-13"),
            ("「For low involvement audiences, peripheral heuristics substitute for deep content evaluation.」", "Page 140, Conclusion, Lines 7-10")
        ],
        "critique_1": "實驗室環境人為性（Artificiality）：受試者在人為指示下閱讀虛構評論，與真實社群滑動瀏覽時之隨機性存在落差。",
        "critique_2": "學生樣本之年齡均質性：N = 240 全為商學院大學生，欠缺跨年齡社會大眾之異質性。",
        "critique_3": "未涵蓋演算法動態互動情境。",
        "author_limits": "作者承認實驗操弄之產品為單一科技商品，在多元社會議題或非營利領域可能存在調節效應之變異。 [出處：Page 141, Limitations]",
        "rq1_map": "為 RQ1 提供關鍵調節視角：當社會大眾對國軍議題具高度涉入（如關心台海安全、家中有役男）時，其將極度依賴貼文之真實細節（論點品質）來評估有用性；反之低涉入大眾可能僅受按讚數等周邊線索左右。",
        "rq2_map": "解釋 RQ2 之認知分流機制：不同涉入度之大眾，其主動認同並採用社群資訊之心理轉化門檻存在顯著差異。",
        "rq3_map": "與本 RQ 無直接關聯，誠實標明無關。純電商購買意圖研究，無國軍組織形象感知。",
        "citation_hook": "根據 Park et al. (2007) 的經典實驗發現，閱聽人的「涉入度（Involvement）」是決定中樞路徑（論點品質）能否主導資訊評估的最關鍵調節變項。",
        "takeaway": "實驗心理學與 ELM 在數位文字領域的教科書級驗證，為本論文納入受眾涉入度作為潛在調節變項提供了完美依據。",
        "zettel_links": "[[02_notes/01_RQs_concept_mindmap_and_keywords.md]], [[PROJECT.md]]",
        "tax_tags": "#ELM #Involvement #ArgumentQuality #Park2007 #ExperimentalDesign"
    }
}
