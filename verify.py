from playwright.sync_api import sync_playwright
import os

def run_cuj(page):
    filepath = f"file://{os.path.abspath('index.html')}"
    page.goto(filepath)
    page.wait_for_timeout(500)

    # Click the chatbot toggle button to open it
    page.locator("#chatbot-toggle").click()
    page.wait_for_timeout(1000)

    # Take a screenshot to show the UI opened
    page.screenshot(path="/home/jules/verification/screenshots/chatbot_opened.png")

    # Send a message to the chatbot
    page.locator("#chatbot-input-field").fill("salom")
    page.locator("#chatbot-send").click()
    page.wait_for_timeout(1000)

    # Send another message to the chatbot
    page.locator("#chatbot-input-field").fill("bog'lanish")
    page.locator("#chatbot-send").click()
    page.wait_for_timeout(1000)

    # Take screenshot of chat interaction
    page.screenshot(path="/home/jules/verification/screenshots/chatbot_interaction.png")
    page.wait_for_timeout(1000)

    # Close chatbot
    page.locator("#chatbot-close").click()
    page.wait_for_timeout(500)

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            record_video_dir="/home/jules/verification/videos"
        )
        page = context.new_page()
        try:
            run_cuj(page)
        finally:
            context.close()
            browser.close()
