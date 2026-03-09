from playwright.sync_api import sync_playwright

def get_ai_response(prompt):

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://chat.openai.com")

        page.fill("textarea", prompt)
        page.keyboard.press("Enter")

        page.wait_for_timeout(5000)

        response = page.locator(".markdown").last.inner_text()

        browser.close()

        return response