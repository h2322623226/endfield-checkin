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


def get_today_slot(calendar: list):
    """從 calendar 找出今天可簽但還沒簽的格子"""
    return next(
        (item for item in calendar if item.get("available") and not item.get("done")),
        None
    )


async def find_checkin_button(page):
    """找到可點擊的簽到按鈕"""
    btn = await page.evaluate_handle("""
        () => {
            const all = document.querySelectorAll('div[class*="sc-nuIvE"]');
            return Array.from(all).find(el => !el.className.includes('dEKIkF')) || null;
        }
    """)
    return btn.as_element()


async def main():
    if not os.path.exists(SESSION_FILE):
        log("❌ 找不到 session.json，請先執行 endfield_login.py")
        return

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(storage_state=SESSION_FILE)
        page = await context.new_page()

        api_result = {}   # 儲存 GET 查詢結果
        post_result = {}  # 儲存 POST 簽到結果

        async def handle_response(response):
            if "attendance" not in response.url:
                return
            try:
                if response.request.method == "GET":
                    data = await response.json()
                    if data.get("code") == 0:
                        api_result["data"] = data["data"]
                elif response.request.method == "POST":
                    data = await response.json()
                    post_result["data"] = data
            except Exception:
                pass

        page.on("response", handle_response)

        try:
            await page.goto(SIGN_IN_URL, wait_until="networkidle")
            await asyncio.sleep(3)

            if api_result.get("data"):
                calendar = api_result["data"].get("calendar", [])
                today_slot = get_today_slot(calendar)

                if today_slot is None:
                    log("✅ 今日已簽到或無可簽到格子（API 判斷）")
                else:
                    log(f"📌 今日待簽獎勵：{today_slot['awardId']}")
                    btn = await find_checkin_button(page)
                    if btn is None:
                        log("⚠️ 找不到簽到按鈕，可能頁面結構有變")
                    else:
                        await btn.click()
                        await asyncio.sleep(2)

                        if post_result.get("data"):
                            data = post_result["data"]
                            if data.get("code") == 0:
                                log("✅ 簽到成功！")
                            else:
                                log(f"❌ 簽到失敗：{data.get('message', '未知錯誤')}")
                        else:
                            log("✅ 點擊完成（未收到 POST 回應）")
            else:
                # fallback：API 未取得時改用原本的 class 判斷
                log("⚠️ 未收到 API 回應，改用 class 判斷")
                btn = await find_checkin_button(page)
                if btn is None:
                    log("✅ 今日已簽到或無可簽到格子（class 判斷）")
                else:
                    await btn.click()
                    await asyncio.sleep(2)
                    log("✅ 點擊完成（fallback）")

        except Exception as e:
            log(f"❌ 執行錯誤：{str(e)[:80]}")
            try:
                await page.screenshot(path="debug.png")
                log("📸 已儲存 debug.png")
            except Exception:
                pass

        finally:
            await browser.close()


if __name__ == "__main__":
    asyncio.run(main())