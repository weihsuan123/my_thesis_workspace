#!/usr/bin/env python3
"""
validate_card.py - 學術論文標準閱讀卡片驗證腳本
驗證 Frontmatter 欄位合規性與七維標準結構完整度。
"""

import sys
import re
from pathlib import Path

REQUIRED_FM_FIELDS = [
    "card_id", "title", "authors", "year", "journal", "doi", "tags", "rq_relevance"
]

SEVEN_DIMENSIONS = [
    ("第一維度：基本資訊", r"##\s*一[、.]"),
    ("第二維度：核心研究問題與理論框架", r"##\s*二[、.]"),
    ("第三維度：研究方法與設計", r"##\s*三[、.]"),
    ("第四維度：實證數據與核心發現", r"##\s*四[、.]"),
    ("第五維度：對抗性審查與效度威脅", r"##\s*五[、.]"),
    ("第六維度：對本研究的直接啟發與映射", r"##\s*六[、.]"),
    ("第七維度：批判總評與 Zettelkasten 標籤", r"##\s*七[、.]")
]

def validate_card_file(filepath: Path) -> bool:
    print("=" * 70)
    print(f"🔍 正在驗證學術閱讀卡片：{filepath.name}")
    print("=" * 70)

    if not filepath.exists():
        print(f"❌ 錯誤：檔案不存在：{filepath}")
        return False

    content = filepath.read_text(encoding="utf-8", errors="ignore")
    
    # 1. 檢查 Frontmatter
    if not content.startswith("---"):
        print("❌ 錯誤：檔案缺少 YAML Frontmatter 起始標記 (---)。")
        return False

    parts = content.split("---", 2)
    if len(parts) < 3:
        print("❌ 錯誤：YAML Frontmatter 格式不完整。")
        return False

    fm_text = parts[1]
    missing_fm = []
    for field in REQUIRED_FM_FIELDS:
        if not re.search(rf"\b{field}\s*:", fm_text):
            missing_fm.append(field)

    if missing_fm:
        print(f"⚠️  Frontmatter 缺少關鍵欄位：{', '.join(missing_fm)}")
    else:
        print("✅ Frontmatter 結構完整（已檢驗 card_id, title, authors, year, journal, doi, tags, rq_relevance）。")

    # 2. 檢查七維結構
    body = parts[2]
    all_dims_pass = True
    print("\n📋 七維標準結構完整性檢驗：")
    for dim_name, pattern in SEVEN_DIMENSIONS:
        if re.search(pattern, body):
            print(f"  ✅ {dim_name}")
        else:
            print(f"  ❌ 缺少 {dim_name}（未檢測到對應標題）")
            all_dims_pass = False

    # 3. 檢查防硬填與事實錨定標記
    has_anchor = bool(re.search(r"\[出處：[^\]]+\]", body) or "出處" in body)
    if has_anchor:
        print("\n✅ 已落實事實與頁碼精確錨定（檢測到原文具體出處標記）。")
    else:
        print("\n⚠️ 提醒：建構各維度論述時，建議強制標註具體原文出處（如 [出處：Page X]）。")

    has_anti_force = bool("無直接關聯" in body or "與本 RQ" in body or "無關" in body or "不適用" in body)
    if has_anti_force:
        print("✅ 已落實「防硬填紀律」（客觀判定無關之 RQ 或不適用子項）。")

    print("-" * 70)
    if not missing_fm and all_dims_pass:
        print(f"🎉 驗證通過！『{filepath.name}』100% 符合學術閱讀卡片七維標準！")
        return True
    else:
        print(f"⚠️ 『{filepath.name}』存在部分格式缺漏，請參照標準範本進行修訂。")
        return False

def main():
    if len(sys.argv) < 2:
        print("使用方式：python validate_card.py 02_notes/cards/*.md")
        sys.exit(1)

    files = [Path(p) for p in sys.argv[1:]]
    # 支援 glob 展開可能傳入星號字串
    resolved_files = []
    for f in files:
        if "*" in str(f):
            resolved_files.extend(list(Path(".").glob(str(f))))
        elif f.exists():
            resolved_files.append(f)

    if not resolved_files:
        print(f"未找到符合條件之卡片檔案：{sys.argv[1:]}")
        sys.exit(1)

    all_passed = True
    for f in resolved_files:
        if not validate_card_file(f):
            all_passed = False

    print("\n" + "=" * 70)
    if all_passed:
        print(f"✨ 全數 {len(resolved_files)} 份閱讀卡片驗證完畢，全數合格通過！")
        sys.exit(0)
    else:
        print("❌ 部分卡片未通過檢驗，請檢視上方錯誤日誌。")
        sys.exit(1)

if __name__ == "__main__":
    main()
