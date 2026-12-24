#!/usr/bin/env bash
# run_card_hub.sh - macOS / Linux 啟動 Streamlit 學術卡片中心
set -e

echo "========================================================"
echo "  啟動 Streamlit 學術卡片中心 (Academic Card Hub)"
echo "========================================================"

# 設定防快取環境變數
export PYTHONDONTWRITEBYTECODE=1

# 優先尋找集中式環境 thesis_env
THESIS_STREAMLIT="$HOME/.venvs/thesis_env/bin/streamlit"

if [ -f "$THESIS_STREAMLIT" ]; then
    echo -e "\033[32m[thesis_env] 使用集中式環境: $THESIS_STREAMLIT\033[0m"
    exec "$THESIS_STREAMLIT" run skills/academic_reading_card/scripts/card_hub_app.py
elif command -v conda >/dev/null 2>&1; then
    echo -e "\033[32m[thesis_env] 透過 conda 啟用 thesis_env 啟動...\033[0m"
    exec conda run -p "$HOME/.venvs/thesis_env" streamlit run skills/academic_reading_card/scripts/card_hub_app.py
elif command -v streamlit >/dev/null 2>&1; then
    echo "[warning] 未找到 thesis_env，使用系統預設 streamlit..."
    exec streamlit run skills/academic_reading_card/scripts/card_hub_app.py
else
    echo -e "\033[31m[error] 找不到 thesis_env 或 streamlit 執行檔，請確認已建立環境。\033[0m"
    exit 1
fi
