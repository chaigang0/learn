#!/usr/bin/env python3
"""截图百度首页"""
from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        page.goto("https://www.baidu.com", wait_until="domcontentloaded", timeout=20000)
        page.wait_for_timeout(3000)  # 等待页面渲染
        screenshot_path = "/Users/zhigangchai/PycharmProjects/llm_ceshi/baidu_screenshot.png"
        page.screenshot(path=screenshot_path, full_page=False)
        title = page.title()
        browser.close()
        print(f"TITLE:{title}")
        print(f"PATH:{screenshot_path}")

if __name__ == "__main__":
    main()
