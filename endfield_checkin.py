"""
Arknights Endfield 自動簽到腳本
用途：每天由工作排程器自動執行，完全背景運行
使用方式：python endfield_checkin.py
"""

import asyncio
import os
from datetime import datetime
from playwright.async_api import async_playwright

SIGN_IN_URL = "https://game.skport.com/endfield/sign-in"
SESSION_FILE = "session.json"
LOG_FILE = "checkin_log.txt"

def log(msg):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{now}] {msg}"
    print(line)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")

def notify(title, msg):
    """跳出 Windows 通知"""
    try:
        from win10toast import ToastNotifier
        ToastNotifier().show_toast(title, msg, duration=10, threaded=True)
    except ImportError:
        # win10toast 未安裝時，改用 Windows 內建 msg 指令
        os.system(f'msg * "{title}: {msg}"')

async def find_checkin_button(page):
    btn = await page.evaluate_handle("""
        () => {
            const all = document.querySelectorAll('div[class*="sc-nuIvE"]');
            return Array.from(all).find(el => !el.className.includes('dEKIkF')) || null;
        }
    """)
    element = btn.as_element()
    return element

async def main():
    if not os.path.exists(SESSION_FILE):
        log("❌ 找不到 session.json，請先執行 endfield_login.py")
        notify("Endfield 簽到失敗", "找不到 session.json，請先執行 endfield_login.py")
        return

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(storage_state=SESSION_FILE)
        page = await context.new_page()

        result = {}

        async def handle_response(response):
            if "attendance" in response.url and response.request.method == "POST":
                try:
                    data = await response.json()
                    result["data"] = data
                except:
                    pass

        page.on("response", handle_response)

        try:
            await page.goto(SIGN_IN_URL, wait_until="networkidle")
            await asyncio.sleep(3)

            btn = await find_checkin_button(page)

            if btn is None:
                log("✅ 今日已簽到或無可簽到格子")
            else:
                await btn.click()
                await asyncio.sleep(2)

                if result.get("data"):
                    data = result["data"]
                    if data.get("code") == 0:
                        log("✅ 簽到成功！")
                    else:
                        msg = f"伺服器回應：{data.get('message', '未知錯誤')}"
                        log(f"❌ 簽到失敗，{msg}")
                        notify("Endfield 簽到失敗", msg)
                else:
                    log("✅ 點擊完成")

        except Exception as e:
            msg = f"執行錯誤：{str(e)[:80]}"
            log(f"❌ {msg}")
            notify("Endfield 簽到失敗", msg)
            try:
                await page.screenshot(path="debug.png")
                log("📸 已儲存 debug.png")
            except:
                pass

        finally:
            await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
