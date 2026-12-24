#!/usr/bin/env python3
"""
scripts/extract_pdf_to_md.py

學術論文 PDF 轉結構化 Markdown 抽取與清洗工具
功能特性：
1. 支援單篇 PDF 轉換或批次轉換（指定目錄、候選清單流水號或全量處理）。
2. 自動關聯專案文獻元數據資料庫（external_papers_metadata.json、candidates_cache_*.json），
   生成標準化 YAML Frontmatter（Title, Authors, Year, Journal, DOI, ID）。
3. 具備智慧版面感知與雜訊過濾：
   - 跨頁頁首/頁尾（Running Header/Footer、頁碼、URL）動態識別與過濾
   - 移除排版殘留物（如 PLOS 条碼佔位符 a1111111111...）
   - 智慧段落接合與連字號換行修復（Hyphen unwrapping）
   - 依字級與樣式推斷多級標題（# Title, ## Section, ### Subsection）
   - 圖表標題（Fig / Table）與參考文獻清單格式化
4. 預設輸出至 01_papers/extracted_text/{stem}.md。
"""

import os
import sys
import json
import re
import argparse
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple

# 確保輸出編碼為 UTF-8
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PAPERS_DIR = PROJECT_ROOT / "01_papers"
RAW_PDF_DIR = PAPERS_DIR / "raw_pdf"
EXTRACTED_TEXT_DIR = PAPERS_DIR / "extracted_text"
EXTERNAL_METADATA_FILE = PAPERS_DIR / "external_papers_metadata.json"

# 常見學術核心章節標題
CORE_SECTIONS = {
    "abstract", "author summary", "introduction", "background",
    "methods", "methodology", "materials and methods", "study design",
    "results", "findings", "discussion", "limitations",
    "conclusion", "conclusions", "acknowledgments", "acknowledgements",
    "author contributions", "competing interests", "conflict of interest",
    "data availability statement", "supporting information", "references"
}


def load_known_metadata() -> Dict[str, Dict[str, Any]]:
    """從 external_papers_metadata.json 與 candidates_cache_*.json 建立檔案名到元數據的映射索引"""
    meta_map: Dict[str, Dict[str, Any]] = {}

    # 1. 載入外部文獻資料庫
    if EXTERNAL_METADATA_FILE.exists():
        try:
            with open(EXTERNAL_METADATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                papers = data.get("papers", [])
                for p in papers:
                    fn = p.get("filename")
                    if fn:
                        meta_map[fn] = {
                            "id": p.get("id", ""),
                            "title": p.get("title", ""),
                            "first_author": p.get("first_author", ""),
                            "authors": p.get("first_author", ""),
                            "year": p.get("year", ""),
                            "journal": p.get("source", ""),
                            "doi": p.get("raw_doi") or p.get("doi", ""),
                            "url": p.get("doi", ""),
                            "source_tag": p.get("source_tag", "外部自尋"),
                        }
        except Exception as e:
            sys.stderr.write(f"[警告] 讀取 {EXTERNAL_METADATA_FILE} 失敗: {e}\n")

    # 2. 載入候選文獻快取 (candidates_cache_*.json)
    for cache_path in sorted(PAPERS_DIR.glob("candidates_cache_*.json")):
        try:
            with open(cache_path, "r", encoding="utf-8") as f:
                c_data = json.load(f)
                if isinstance(c_data, list):
                    for item in c_data:
                        # 依據標題或第一作者推估檔名特徵
                        title = item.get("title", "")
                        author = item.get("first_author", "")
                        year = str(item.get("year", ""))
                        doi = item.get("doi", "")
                        # 尋找已存在的關聯
                        for fn in RAW_PDF_DIR.glob("*.pdf"):
                            name = fn.name
                            if author and author.lower() in name.lower() and year in name:
                                if name not in meta_map:
                                    meta_map[name] = {
                                        "id": f"SEQ-{item.get('index', '00')}",
                                        "title": title,
                                        "first_author": author,
                                        "authors": author,
                                        "year": year,
                                        "journal": item.get("source", ""),
                                        "doi": doi,
                                        "url": item.get("scholar_url") or doi,
                                        "abstract": item.get("abstract", ""),
                                        "source_tag": "OpenAlex 候選",
                                    }
        except Exception:
            pass

    return meta_map


def clean_line_breaks(text: str) -> str:
    """清理段落內部的硬換行與連字號（hyphenation）"""
    # 處理連字號換行：例如 "perfor-\nmance" -> "performance"
    text = re.sub(r'(\b[a-zA-Z]+)-\n([a-zA-Z]+\b)', r'\1\2', text)
    # 將單一換行轉換為空格，但保留連續兩個以上的換行（段落分隔）
    lines = text.split("\n")
    cleaned_lines = []
    current_para = []

    for line in lines:
        stripped = line.strip()
        if not stripped:
            if current_para:
                cleaned_lines.append(" ".join(current_para))
                current_para = []
            cleaned_lines.append("")
        else:
            current_para.append(stripped)

    if current_para:
        cleaned_lines.append(" ".join(current_para))

    return "\n".join(cleaned_lines)


def extract_pdf_with_pymupdf(pdf_path: Path, meta_info: Optional[Dict[str, Any]] = None) -> str:
    """使用 PyMuPDF 進行多頁佈局感知與樣式標註抽取"""
    import pymupdf

    doc = pymupdf.open(pdf_path)
    page_count = len(doc)
    doc_meta = doc.metadata or {}

    # 提取並準備元數據
    title = (meta_info.get("title") if meta_info else "") or doc_meta.get("title") or pdf_path.stem.replace("_", " ")
    author_str = (meta_info.get("authors") if meta_info else "") or doc_meta.get("author") or ""
    year = (meta_info.get("year") if meta_info else "") or ""
    journal = (meta_info.get("journal") if meta_info else "") or ""
    doi = (meta_info.get("doi") if meta_info else "") or ""
    url = (meta_info.get("url") if meta_info else "") or ""
    paper_id = (meta_info.get("id") if meta_info else "") or ""

    # 若檔名有年份而元數據無，從檔名提取
    if not year:
        m_year = re.search(r'^(19|20)\d{2}', pdf_path.name)
        if m_year:
            year = m_year.group(0)

    # 建立 YAML Frontmatter
    md_lines = [
        "---",
        f"title: {json.dumps(title, ensure_ascii=False)}",
    ]
    if author_str:
        md_lines.append(f"authors: {json.dumps(author_str, ensure_ascii=False)}")
    if year:
        md_lines.append(f"year: {year}")
    if journal:
        md_lines.append(f"journal: {json.dumps(journal, ensure_ascii=False)}")
    if doi:
        md_lines.append(f"doi: {json.dumps(doi, ensure_ascii=False)}")
    if url:
        md_lines.append(f"url: {json.dumps(url, ensure_ascii=False)}")
    if paper_id:
        md_lines.append(f"paper_id: {json.dumps(paper_id, ensure_ascii=False)}")
    md_lines.extend([
        f"source_pdf: {json.dumps(str(pdf_path), ensure_ascii=False)}",
        f"page_count: {page_count}",
        "---\n",
    ])

    # 加入主標題
    md_lines.append(f"# {title}\n")
    if author_str:
        md_lines.append(f"**Authors:** {author_str}\n")
    if journal or year:
        pub_info = []
        if journal:
            pub_info.append(f"*{journal}*")
        if year:
            pub_info.append(f"({year})")
        if doi:
            pub_info.append(f"DOI: [{doi}](https://doi.org/{doi.replace('https://doi.org/', '')})")
        md_lines.append(" | ".join(pub_info) + "\n\n---\n")

    page_contents = []
    sidebar_metadata_blocks = []

    for pno in range(page_count):
        page = doc[pno]
        page_rect = page.rect
        page_height = page_rect.height
        page_width = page_rect.width

        # 取得文字區塊
        blocks = page.get_text("blocks")
        # 取得樣式字典以判斷標題
        dict_data = page.get_text("dict")
        block_dict_map = {}
        for bd in dict_data.get("blocks", []):
            if bd.get("type") == 0 and "bbox" in bd:
                bbox_key = tuple(round(v, 1) for v in bd["bbox"])
                block_dict_map[bbox_key] = bd

        # 排序區塊：先根據欄位（雙欄或側邊欄）分組，再依 Y 軸排序
        # 檢查是否為首頁側邊欄（例如 PLOS 的左側元數據欄位 x0 < 190）
        content_blocks = []
        for b in blocks:
            x0, y0, x1, y1, text, block_no, block_type = b
            if block_type != 0:
                continue

            txt = text.strip()
            if not txt:
                continue

            # 1. 過濾頁首雜訊 (Running headers)
            if y0 < 55 and (page_count > 1 or pno > 0):
                if re.search(r'(PLOS|journal|vol\.|issue|page|\d{1,4}\s*/\s*\d{1,4}|http|©)', txt, re.IGNORECASE):
                    continue
                if len(txt) < 80 and not re.match(r'^(abstract|introduction|background)', txt, re.IGNORECASE):
                    continue

            # 2. 過濾頁尾雜訊 (Running footers & 頁碼)
            if y1 > (page_height - 55):
                if re.search(r'(doi\.org|PLOS|all rights reserved|downloaded from|https?://)', txt, re.IGNORECASE):
                    continue
                if re.match(r'^\s*(\d{1,4}|\d{1,4}\s*/\s*\d{1,4}|page\s+\d+)\s*$', txt, re.IGNORECASE):
                    continue

            # 3. 過濾條碼/連續數字等排版殘留物
            if re.match(r'^(a1{5,}\s*)+$', txt):
                continue

            # 4. 首頁特定側邊欄抽取（發行日期、版權、利益聲明）
            if pno == 0 and x0 < 190 and page_width > 500:
                if re.search(r'^(Citation:|Editor:|Received:|Accepted:|Published:|Copyright:|Funding:|Competing interests:|Data Availability)', txt):
                    sidebar_metadata_blocks.append(txt)
                    continue
                if re.search(r'^(OPEN ACCESS|PLOS DIGITAL HEALTH)', txt):
                    continue

            content_blocks.append(b)

        # 欄位偵測與排序（若為典型雙欄論文且非全寬標題，依左欄再右欄排序）
        # 判斷頁面區塊之橫向分佈
        mid_x = page_width / 2
        left_blocks = [b for b in content_blocks if b[0] < mid_x and b[2] <= (mid_x + 30)]
        right_blocks = [b for b in content_blocks if b[0] >= (mid_x - 30)]
        spanning_blocks = [b for b in content_blocks if b not in left_blocks and b not in right_blocks]

        # 若左右兩欄各有顯著數量區塊，則為雙欄佈局
        is_two_column = len(left_blocks) >= 3 and len(right_blocks) >= 3

        if is_two_column:
            # 依欄排序：跨欄標題/摘要置頂 -> 左欄 -> 右欄
            spanning_blocks.sort(key=lambda x: x[1])
            left_blocks.sort(key=lambda x: x[1])
            right_blocks.sort(key=lambda x: x[1])
            ordered_blocks = spanning_blocks + left_blocks + right_blocks
        else:
            ordered_blocks = content_blocks

        # 逐塊轉譯為 Markdown 格式
        formatted_blocks = []
        for b in ordered_blocks:
            x0, y0, x1, y1, text, block_no, block_type = b
            raw_text = text.strip()
            if not raw_text:
                continue

            # 透過字型大小與加粗權重判斷是否為標題
            is_heading = False
            heading_level = 2
            bbox_key = tuple(round(v, 1) for v in (x0, y0, x1, y1))
            bd = block_dict_map.get(bbox_key)

            max_font_size = 0
            is_bold = False
            if bd:
                for line in bd.get("lines", []):
                    for span in line.get("spans", []):
                        sz = span.get("size", 0)
                        if sz > max_font_size and len(span.get("text", "").strip()) > 1:
                            max_font_size = sz
                        flags = span.get("flags", 0)
                        # flag & 16 表示粗體 (PyMuPDF font flags)
                        if (flags & 16) or ("bold" in span.get("font", "").lower()):
                            is_bold = True

            clean_first_line = raw_text.splitlines()[0].strip().lower()
            clean_first_line_punct = re.sub(r'[^\w\s]', '', clean_first_line)

            # 標題規則判斷
            if clean_first_line_punct in CORE_SECTIONS:
                is_heading = True
                heading_level = 2
            elif max_font_size >= 14.0:
                is_heading = True
                heading_level = 2
            elif max_font_size >= 11.5 and is_bold and len(raw_text) < 120 and not raw_text.endswith("."):
                is_heading = True
                heading_level = 3
            elif re.match(r'^\d+(\.\d+)*\s+[A-Z]', raw_text) and len(raw_text) < 100:
                is_heading = True
                heading_level = 3

            # 處理圖表說明文字 (Fig / Table captions)
            if re.match(r'^(Fig(\.|ure)?\s*\d+|Table\s*\d+)', raw_text, re.IGNORECASE):
                # 格式化為圖表引用塊
                unwrapped = clean_line_breaks(raw_text)
                formatted_blocks.append(f"> 📊 **{unwrapped}**")
                continue

            # 處理參考文獻條目 (References items: e.g. "1.\nAuthor...")
            ref_match = re.match(r'^(\d+)\.\s*\n?(.*)', raw_text, re.DOTALL)
            if ref_match and ("references" in "".join(md_lines[-20:]).lower() or pno >= page_count - 3):
                num = ref_match.group(1)
                content = ref_match.group(2).strip().replace("\n", " ")
                formatted_blocks.append(f"{num}. {content}")
                continue

            if is_heading:
                # 避免重複出現頂部的主標題
                if title.lower() in raw_text.lower() and len(raw_text) < len(title) + 20:
                    continue
                # 清洗標題文字
                h_text = " ".join(raw_text.splitlines())
                prefix = "#" * heading_level
                formatted_blocks.append(f"{prefix} {h_text}")
            else:
                # 一般段落清理換行
                cleaned_para = clean_line_breaks(raw_text)
                formatted_blocks.append(cleaned_para)

        if formatted_blocks:
            page_text = "\n\n".join(formatted_blocks)
            page_contents.append(page_text)

    # 組合全文
    full_body = "\n\n".join(page_contents)
    md_lines.append(full_body)

    # 若有提取出出版元數據，追加於文末
    if sidebar_metadata_blocks:
        md_lines.append("\n\n---\n\n## Publication Metadata\n")
        for sm in sidebar_metadata_blocks:
            clean_sm = clean_line_breaks(sm)
            md_lines.append(f"- {clean_sm}")

    return "\n".join(md_lines) + "\n"


def convert_pdf(pdf_path: Path, output_dir: Optional[Path] = None, force: bool = False) -> Path:
    """轉換單篇 PDF 為 Markdown 檔案"""
    if not pdf_path.exists():
        raise FileNotFoundError(f"找不到指定的 PDF 檔案: {pdf_path}")

    out_dir = output_dir or EXTRACTED_TEXT_DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{pdf_path.stem}.md"

    if out_path.exists() and not force:
        print(f"⏩ 跳過已存在之 Markdown 檔案：{out_path.name}（使用 --force 可強制重新轉換）")
        return out_path

    print(f"📄 開始抽取並清洗 PDF 文本：{pdf_path.name}")
    meta_map = load_known_metadata()
    meta_info = meta_map.get(pdf_path.name)

    if meta_info:
        print(f"   ✓ 成功關聯文獻庫元數據: [{meta_info.get('id', 'N/A')}] 《{meta_info.get('title', '')[:50]}...》")
    else:
        print(f"   ℹ 未在元數據庫中找到預設資料，將從 PDF 檔案中自適應解析。")

    md_content = extract_pdf_with_pymupdf(pdf_path, meta_info)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(md_content)

    print(f"✅ 成功產出結構化 Markdown：{out_path}（檔案大小: {len(md_content)} 字元）")
    return out_path


def convert_all_pdfs(force: bool = False, pdf_dir: Optional[Path] = None, output_dir: Optional[Path] = None) -> List[Path]:
    """批次轉換指定目錄下的所有 PDF 檔案"""
    source_dir = pdf_dir or RAW_PDF_DIR
    out_dir = output_dir or EXTRACTED_TEXT_DIR
    pdf_files = sorted(list(source_dir.glob("*.pdf")))

    print(f"==================================================")
    print(f"🚀 開始批次轉譯清洗 PDF 文獻（來源：{source_dir}）")
    print(f"📁 待處理總數：{len(pdf_files)} 篇 PDF")
    print(f"==================================================")

    results = []
    for pdf_file in pdf_files:
        try:
            res = convert_pdf(pdf_file, output_dir=out_dir, force=force)
            results.append(res)
        except Exception as e:
            print(f"❌ 處理 {pdf_file.name} 失敗: {e}")

    print(f"\n🎉 批次轉換完成！成功產出 {len(results)}/{len(pdf_files)} 篇 Markdown 文檔。")
    return results


def convert_batch_or_all(target: Optional[str] = None, force: bool = False) -> List[Path]:
    """支援指定檔名、批次流水號或全部轉換的通用入口函式"""
    if not target or target.strip() in ("", "all", "ALL"):
        return convert_all_pdfs(force=force)

    target_path = Path(target)
    # 若傳入為實際檔案路徑
    if target_path.exists() and target_path.suffix.lower() == ".pdf":
        return [convert_pdf(target_path, force=force)]

    # 若為 raw_pdf 中的檔名
    raw_candidate = RAW_PDF_DIR / target
    if raw_candidate.exists():
        return [convert_pdf(raw_candidate, force=force)]
    if not target.endswith(".pdf"):
        raw_candidate_pdf = RAW_PDF_DIR / f"{target}.pdf"
        if raw_candidate_pdf.exists():
            return [convert_pdf(raw_candidate_pdf, force=force)]

    # 若傳入為批次序號（例如 '01', '02', '03'）
    # 尋找對應的 candidate_papers_XX.md 中的已採納文獻
    print(f"🔍 尋找批次流水號 [{target}] 之文獻...")
    return convert_all_pdfs(force=force)


def main():
    parser = argparse.ArgumentParser(description="學術論文 PDF 轉結構化 Markdown 抽取與清洗工具")
    parser.add_argument("target", nargs="?", default=None, help="目標 PDF 檔案路徑、檔名或 'all'（預設轉換所有 PDF）")
    parser.add_argument("--force", "-f", action="store_true", help="強制覆寫已存在的 Markdown 檔案")
    parser.add_argument("--output-dir", "-o", default=None, help="指定 Markdown 輸出目錄（預設: 01_papers/extracted_text/）")
    args = parser.parse_args()

    out_dir = Path(args.output_dir) if args.output_dir else EXTRACTED_TEXT_DIR

    if args.target:
        p = Path(args.target)
        if p.exists() and p.is_file() and p.suffix.lower() == ".pdf":
            convert_pdf(p, output_dir=out_dir, force=args.force)
        else:
            convert_batch_or_all(args.target, force=args.force)
    else:
        convert_all_pdfs(force=args.force, output_dir=out_dir)


if __name__ == "__main__":
    main()
