"""
Arknights Endfield 登入工具
用途：手動執行一次，產生 session.json 供簽到腳本使用
使用方式：python endfield_login.py
"""

import asyncio
from playwright.async_api import async_playwright

SIGN_IN_URL = "https://game.skport.com/endfield/sign-in"
SESSION_FILE = "session.json"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()

        print("=" * 50)
        print("請在開啟的瀏覽器中完成登入")
        print("登入成功後，請按 Enter 繼續...")
        print("=" * 50)

        await page.goto(SIGN_IN_URL)
        input("登入完成後按 Enter...")

        await context.storage_state(path=SESSION_FILE)
        print(f"✅ Session 已儲存到 {SESSION_FILE}")
        print("之後每天只需執行 endfield_checkin.py 即可自動簽到")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
