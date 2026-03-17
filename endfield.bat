@echo off
chcp 65001 >nul
title Endfield 自動簽到工具

cd /d "%~dp0"

echo ================================================
echo   Arknights Endfield 自動簽到工具
echo ================================================
echo.

:: 檢查 Python 是否安裝
python --version >nul 2>&1
if errorlevel 1 (
    echo [錯誤] 找不到 Python，請先安裝 Python 3.x
    echo 下載網址：https://www.python.org/downloads/
    pause
    exit /b 1
)

:: 檢查 Playwright 是否安裝
python -c "import playwright" >nul 2>&1
if errorlevel 1 (
    echo [提示] 正在安裝必要套件，請稍候...
    pip install playwright >nul 2>&1
    playwright install chromium >nul 2>&1
    echo [完成] 套件安裝完畢
    echo.
)

:: 檢查 session.json 是否存在
if not exist "session.json" (
    echo [提示] 尚未登入，即將開啟登入視窗...
    echo        請在瀏覽器中完成登入後，視窗會自動關閉
    echo.
    python endfield_login.py
    if errorlevel 1 (
        echo [錯誤] 登入失敗，請重新執行本程式
        pause
        exit /b 1
    )
    echo [完成] 登入成功！
    echo.
) else (
    echo [提示] 已找到登入資料，直接執行簽到
    echo.
)

:: 執行簽到
echo [執行] 正在簽到中，請稍候...
python endfield_checkin.py

echo.
echo [完成] 執行結束，結果請查看 checkin_log.txt
echo.
pause