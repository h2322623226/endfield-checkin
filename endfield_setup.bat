@echo off
chcp 65001 >nul
title Endfield 排程設定工具

cd /d "%~dp0"

echo ================================================
echo   Endfield 自動簽到 - 工作排程設定
echo   （此程式只需執行一次）
echo ================================================
echo.
echo 設定前請先準備好 pythonw.exe 的完整路徑
echo.
echo 取得方式：
echo   1. 開啟 CMD
echo   2. 輸入： where pythonw
echo   3. 複製顯示的路徑
echo.
echo 腳本所在位置：
echo %~dp0
echo.
pause

echo.
set /p PYTHONW_PATH=貼上 pythonw.exe 路徑：
echo.
set /p TASK_TIME=每天執行時間 (HH:MM)：
echo.

if not exist "%PYTHONW_PATH%" (
    echo [錯誤] 路徑不存在，請確認後重新執行
    pause
    exit /b 1
)

schtasks /create /tn "EndfieldCheckin" /tr "\"%PYTHONW_PATH%\" \"%~dp0endfield_checkin.py\"" /sc daily /st %TASK_TIME% /f >nul 2>&1

if errorlevel 1 (
    echo [錯誤] 排程建立失敗
    echo 請用滑鼠右鍵點選本程式，選擇以系統管理員身份執行
) else (
    echo [完成] 排程設定成功！
    echo 每天 %TASK_TIME% 將自動在背景執行簽到
    echo 結果可查看：%~dp0checkin_log.txt
)

echo.
pause