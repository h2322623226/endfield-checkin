# Arknights Endfield 每日自動簽到工具

自動完成 [SKPORT](https://game.skport.com/endfield/sign-in) 每日簽到，完全背景執行，失敗時跳出 Windows 通知。

## 功能

- 每天自動簽到，不需要手動開啟網頁
- 完全背景執行，不顯示任何視窗
- 簽到失敗時跳出 Windows 通知
- 記錄每次簽到結果到 `checkin_log.txt`

## 環境需求

- Windows 10 / 11
- Python 3.8 以上
- 套件：`playwright`、`win10toast`（選裝）

## 安裝步驟

**1. 安裝 Python 套件**

```bash
pip install playwright
pip install win10toast
```

**2. 安裝 Chromium 瀏覽器**

```bash
playwright install chromium
```

**3. 下載本專案**

直接下載 ZIP 或 clone：

```bash
git clone https://github.com/h2322623226/endfield-checkin.git
cd endfield-checkin
```

## 使用方式

### 第一次使用：登入並產生 session

```bash
python endfield_login.py
```

執行後會開啟瀏覽器視窗，完成登入後按 Enter，會在同資料夾產生 `session.json`。

> ⚠️ `session.json` 包含你的登入資訊，請勿上傳到公開的 GitHub Repository。

### 每天自動簽到

```bash
python endfield_checkin.py
```

完全背景執行，簽到成功不會有任何提示，失敗才跳出通知。

---

## 設定 Windows 工作排程器（自動執行）

1. 按 `Win + R`，輸入 `taskschd.msc`，按 Enter
2. 右側點「**建立基本工作**」
3. 名稱填：`Endfield 每日簽到`
4. 觸發程序選「**每天**」，時間設 `00:05:00`
5. 動作選「**啟動程式**」，填入以下資訊：

| 欄位 | 內容 |
|------|------|
| 程式或指令碼 | `python` 的完整路徑，例如 `C:\Users\你的帳號\AppData\Local\Programs\Python\Python313\python.exe` |
| 新增引數 | `C:\你的路徑\endfield_checkin.py` |
| 開始位置 | `C:\你的路徑\`（腳本所在資料夾） |

> Python 路徑可在 cmd 輸入 `where python` 查詢。

6. 完成後右鍵點該工作 →「**執行**」測試是否正常

### 刪除排程

1. 開啟工作排程器（`taskschd.msc`）
2. 左側點「**工作排程器程式庫**」
3. 找到「Endfield 每日簽到」→ 右鍵 →「**刪除**」

---

## Session 過期處理

`session.json` 不會永久有效，當簽到開始失敗時，重新執行登入即可：

```bash
python endfield_login.py
```

---

## 檔案說明

| 檔案 | 說明 |
|------|------|
| `endfield_login.py` | 第一次使用時執行，產生 `session.json` |
| `endfield_checkin.py` | 每天由工作排程器自動執行 |
| `session.json` | 登入狀態（自動產生，請勿上傳） |
| `checkin_log.txt` | 簽到記錄（自動產生） |
| `debug.png` | 除錯截圖（簽到失敗時可查看） |

---

## 注意事項

- 本工具使用瀏覽器自動化模擬點擊，並非直接呼叫 API
- 請確認使用前符合 SKPORT 服務條款
- `session.json` 包含登入憑證，請妥善保管，加入 `.gitignore`

## .gitignore 建議設定

```
session.json
checkin_log.txt
debug.png
__pycache__/
```
