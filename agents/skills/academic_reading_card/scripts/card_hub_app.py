"""
card_hub_app.py - 學術論文閱讀卡片中心 (Streamlit Academic Card Hub)
用於瀏覽、檢核、統計與檢視 02_notes/cards/ 內的七維原子學術閱讀卡片。
"""

import os
import re
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="學術論文閱讀卡片中心",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 定義路徑
BASE_DIR = Path(__file__).resolve().parents[3]
CARDS_DIR = BASE_DIR / "02_notes" / "cards"
TEMPLATE_PATH = Path(__file__).resolve().parents[1] / "resources" / "card_template.md"
PROJECT_MD = BASE_DIR / "PROJECT.md"
PROJECT_V01 = BASE_DIR / "05_project_history" / "PROJECT.v01.md"

CARDS_DIR.mkdir(parents=True, exist_ok=True)

st.title("🎓 學術論文閱讀卡片中心 (Academic Card Hub)")
st.caption("基於 Zettelkasten 卡片盒筆記法與七維批判精讀標準之文獻管理樞紐")

# 側邊欄：研究背景與導航
with st.sidebar:
    st.header("📌 論文研究主題")
    st.info("軍服外的聲音：Threads平台國軍敘事特性對社會大眾軍事形象感知之影響研究")
    
    st.markdown("### 🎯 核心研究問題 (RQs)")
    st.markdown(
        """
        - **RQ1**: 基層官兵貼文真實性/可信度對有用性感知的影響
        - **RQ2**: 社會大眾知覺評價轉化與社群資訊採用行為
        - **RQ3**: 資訊採用對國軍形象之整體評價影響
        """
    )
    st.divider()
    st.caption("執行環境：集中式虛擬環境 `thesis_env` (Python 3.13)")
    st.caption("防快取狀態：`PYTHONDONTWRITEBYTECODE=1`")

# 讀取卡片清單
card_files = sorted(list(CARDS_DIR.glob("*.md")))

# 主分頁
tab1, tab2, tab3 = st.tabs(["📚 卡片庫瀏覽", "📊 文獻統計與 RQ 映射", "📝 新建/範本指南"])

with tab1:
    col_search, col_filter = st.columns([3, 1])
    with col_search:
        search_query = st.text_input("🔍 搜尋卡片關鍵字 (篇名、作者、理論、變數)", "")
    with col_filter:
        rq_filter = st.selectbox("依 RQ 篩選", ["全部", "RQ1", "RQ2", "RQ3"])

    if not card_files:
        st.warning("⚠️ 目前 `02_notes/cards/` 目錄下尚未建立任何閱讀卡片。")
        st.info("💡 您可以使用 `academic-reading-card` Skill 針對 `01_papers/extracted_text/` 內的論文全文產出標準七維卡片。")
    else:
        filtered_cards = []
        for cf in card_files:
            content = cf.read_text(encoding="utf-8", errors="ignore")
            if search_query.lower() in content.lower():
                if rq_filter == "全部" or rq_filter in content:
                    filtered_cards.append((cf, content))

        st.write(f"共找到 **{len(filtered_cards)}** 篇符合條件的閱讀卡片：")
        for cf, content in filtered_cards:
            with st.expander(f"📄 {cf.name}", expanded=False):
                st.markdown(content)

with tab2:
    st.subheader("📊 文獻庫概況")
    col1, col2, col3 = st.columns(3)
    col1.metric("已建置卡片總數", len(card_files))
    
    rq1_count = sum(1 for cf in card_files if "RQ1" in cf.read_text(encoding="utf-8", errors="ignore"))
    rq2_count = sum(1 for cf in card_files if "RQ2" in cf.read_text(encoding="utf-8", errors="ignore"))
    rq3_count = sum(1 for cf in card_files if "RQ3" in cf.read_text(encoding="utf-8", errors="ignore"))
    
    col2.metric("關聯至 RQ1/RQ2", f"{rq1_count} / {rq2_count} 篇")
    col3.metric("關聯至 RQ3", f"{rq3_count} 篇")
    
    st.markdown("---")
    st.markdown("#### 論文規格書狀態")
    if PROJECT_MD.exists():
        st.success("已檢測到根目錄 `PROJECT.md` 規範規格。")
    elif PROJECT_V01.exists():
        st.info("已檢測到 `05_project_history/PROJECT.v01.md` 歷史規格。")
    else:
        st.warning("未偵測到 `PROJECT.md`。")

with tab3:
    st.subheader("📝 七維標準卡片結構範本")
    st.markdown(
        """
        標準學術閱讀卡片包含以下七大維度：
        1. **基本資訊 (Metadata)**：文獻篇名、作者、年份、期刊等級、DOI。
        2. **理論架構 (Theoretical Framework)**：核心理論、中介/調節機制、因果鏈結。
        3. **研究方法與樣本 (Methodology & Sample)**：研究設計、抽樣方式、樣本代表性。
        4. **實證數據與統計 (Empirical Evidence)**：效應值、顯著性、迴歸係數。
        5. **關鍵研究發現 (Key Findings)**：實證結論與理論意涵。
        6. **效度威脅與極限 (Validity Threats & Limitations)**：內部效度、外部推論限制。
        7. **本專案映射 (Project Mapping)**：直接對應至本研究之 RQ1、RQ2 或 RQ3 的啟示。
        """
    )
    if TEMPLATE_PATH.exists() and TEMPLATE_PATH.stat().st_size > 0:
        template_content = TEMPLATE_PATH.read_text(encoding="utf-8")
        st.code(template_content, language="markdown")
    else:
        st.info("範本可隨時透過 `academic-reading-card` Skill 呼叫與填寫。")
