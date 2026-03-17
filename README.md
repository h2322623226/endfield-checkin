# Arknights Endfield 每日自動簽到工具

自動完成 [SKPORT](https://game.skport.com/endfield/sign-in) 每日簽到，完全背景執行，簽到結果記錄至 `checkin_log.txt`。

---

## 功能

- 每天自動簽到，不需手動開啟網頁
- 完全背景執行，不顯示任何視窗
- 透過攔截 API 回應判斷簽到狀態，UI 變動容錯性高
- 簽到結果完整記錄至 `checkin_log.txt`
- 失敗時截圖存為 `debug.png` 供排查

---

## 系統需求

- Windows 10 / 11
- Python 3.8 以上
- 套件：`playwright`

---

## 快速開始

**第一次使用時執行一次 `endfield.bat`**，它會自動完成所有安裝與設定：

1. 雙擊 `endfield.bat`
2. 跟著提示完成瀏覽器登入
3. 完成後關閉視窗

之後透過工作排程器每天自動執行即可，不需再手動操作。

---

## 詳細安裝（手動）

如不使用 `endfield.bat`，可自行安裝：

**1. 安裝套件**

```bash
pip install playwright
playwright install chromium
```

**2. 下載專案**

直接下載 ZIP 或 clone：

```bash
git clone https://github.com/h2322623226/endfield-checkin
cd endfield-checkin
```

**3. 初次登入**

```bash
python endfield_login.py
```

執行後會開啟瀏覽器，完成登入後在終端按 Enter，程式會將登入狀態儲存至 `session.json`。

> ⚠️ `session.json` 包含你的登入資訊，請勿上傳到公開的 GitHub Repository。

**4. 測試簽到**

```bash
python endfield_checkin.py
```

---

## 設定 Windows 工作排程器（自動執行）

### 方法一：使用 `endfield_setup.bat`（推薦）

以系統管理員身份執行 `endfield_setup.bat`，依照提示輸入 Python 路徑與每日執行時間，即可自動建立排程。

### 方法二：手動建立

1. `Win + R` → 輸入 `taskschd.msc` → Enter
2. 右側點「**建立基本工作**」
3. 名稱填：`Endfield 每日簽到`
4. 觸發程序選「**每天**」，時間建議設 `00:18:00`
5. 動作選「**啟動程式**」：

| 欄位 | 內容 |
|------|------|
| 程式或指令碼 | `pythonw.exe` 的完整路徑，例如 `C:\...\Python313\pythonw.exe` |
| 新增引數 | `C:\你的路徑\endfield_checkin.py` |
| 開始位置 | `C:\你的路徑\`（腳本所在資料夾） |

> 使用 `pythonw.exe` 而非 `python.exe` 可避免跳出命令提示字元視窗。
> Python 路徑可在 cmd 執行 `where python` 查詢。

6. 右鍵該工作 → 「**執行**」確認是否正常

### 刪除排程

1. 開啟 `taskschd.msc`
2. 左側「工作排程器程式庫」→ 找到「Endfield 每日簽到」→ 右鍵 → 「**刪除**」

---

## 查看簽到記錄

所有執行結果都記錄在 `checkin_log.txt`，可直接用記事本開啟：

```
[2025-01-01 00:05:01] ✅ 簽到成功
[2025-01-02 00:05:01] 📌 今日已簽到，略過
[2025-01-03 00:05:02] ❌ 簽到失敗：...
```

失敗時同步截圖至 `debug.png`，可搭配 log 一起查看。

---

## Session 過期處理

`session.json` 不會永久有效。當 log 出現連續失敗時，重新執行登入即可：

```bash
python endfield_login.py
```

或刪除 `session.json` 後重新執行 `endfield.bat`。

---

## 檔案說明

| 檔案 | 說明 |
|------|------|
| `endfield.bat` | 一鍵啟動：自動安裝環境、登入、執行簽到 |
| `endfield_setup.bat` | 自動建立 Windows 工作排程器任務 |
| `endfield_login.py` | 開啟瀏覽器完成登入，儲存 `session.json` |
| `endfield_checkin.py` | 核心簽到腳本，由排程器每天自動呼叫 |
| `session.json` | 登入狀態快取（自動產生，**請勿上傳至公開儲存庫**） |
| `checkin_log.txt` | 簽到記錄（自動產生） |
| `debug.png` | 簽到失敗時的瀏覽器截圖 |

---

## 安全性說明

`session.json` 包含你的登入 cookie，任何人取得此檔案即可以你的身份進行簽到。

- **請勿** 將此檔案上傳至 GitHub 或任何公開平台
- 專案已提供 `.gitignore`，預設排除此檔案
- 如懷疑 session 外洩，重新登入 SKPORT 後刪除 `session.json` 並重新產生

---

## 注意事項

- 本工具使用瀏覽器自動化模擬使用者操作，不直接呼叫私有 API
- 請確認使用前符合 SKPORT 服務條款
- 僅支援 Windows 平台
