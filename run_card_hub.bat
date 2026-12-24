@echo off
chcp 65001 > nul
title Streamlit 學術卡片中心

echo ========================================================
echo   啟動 Streamlit 學術卡片中心 (Academic Card Hub)
echo ========================================================

:: 設定防快取環境變數
set PYTHONDONTWRITEBYTECODE=1

:: 優先偵測集中式虛擬環境 thesis_env
set "STREAMLIT_EXE="
if exist "%USERPROFILE%\.venvs\thesis_env\Scripts\streamlit.exe" (
    set "STREAMLIT_EXE=%USERPROFILE%\.venvs\thesis_env\Scripts\streamlit.exe"
) else if exist "%USERPROFILE%\anaconda3\envs\thesis_env\Scripts\streamlit.exe" (
    set "STREAMLIT_EXE=%USERPROFILE%\anaconda3\envs\thesis_env\Scripts\streamlit.exe"
) else (
    where streamlit >nul 2>nul
    if %ERRORLEVEL% equ 0 (
        set "STREAMLIT_EXE=streamlit"
    )
)

if not "%STREAMLIT_EXE%"=="" (
    echo [thesis_env] 使用直譯器/執行檔: %STREAMLIT_EXE%
    "%STREAMLIT_EXE%" run "skills\academic_reading_card\scripts\card_hub_app.py"
) else (
    echo [thesis_env] 嘗試使用 conda 啟動...
    conda run -p "%USERPROFILE%\.venvs\thesis_env" streamlit run "skills\academic_reading_card\scripts\card_hub_app.py"
    if %ERRORLEVEL% neq 0 (
        echo [錯誤] 找不到 thesis_env 虛擬環境，請先確認已建立集中式虛擬環境。
        pause
    )
)
