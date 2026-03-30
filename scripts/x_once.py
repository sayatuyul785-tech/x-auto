from playwright.sync_api import sync_playwright
import os
import time

TWEET_URL = os.environ.get("TWEET_URL", "").strip()
REPLY_TEXT = os.environ.get("REPLY_TEXT", "").strip()

DO_LIKE = os.environ.get("DO_LIKE", "0") == "1"
DO_FOLLOW_AUTHOR = os.environ.get("DO_FOLLOW_AUTHOR", "0") == "1"
DO_REPLY = os.environ.get("DO_REPLY", "0") == "1"

def wait_enter(msg: str):
    input(f"\n{msg}\nPress Enter to continue... ")

def main():
    if not TWEET_URL:
        raise SystemExit("Set TWEET_URL env var to the tweet link you want to act on.")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        ctx = browser.new_context()  # ephemeral; does not persist after close
        page = ctx.new_page()

        # Step 1: login manually
        page.goto("https://x.com/login", wait_until="domcontentloaded")
        wait_enter("Please log in to X in the opened browser window (handle 2FA/captcha if shown).")

        # Step 2: navigate to tweet
        page.goto(TWEET_URL, wait_until="domcontentloaded")
        page.wait_for_timeout(2000)

        # Simple check: tweet article present
        page.wait_for_selector("article", timeout=30000)

        # Safety confirmation before any action
        print("\nReady to act on:", page.url)
        print("Planned actions:",
              f"like={DO_LIKE}, follow_author={DO_FOLLOW_AUTHOR}, reply={DO_REPLY}")
        wait_enter("Confirm you are on the correct tweet and want to proceed with the planned actions.")

        # Like
        if DO_LIKE:
            like_btn = page.locator("[data-testid='like']")
            if like_btn.count() == 0:
                raise SystemExit("Like button not found. UI may differ or you may already have liked it.")
            like_btn.first.click()
            page.wait_for_timeout(1200)

        # Follow author (from the tweet page)
        if DO_FOLLOW_AUTHOR:
            follow_btn = page.locator("[data-testid$='-follow']")
            if follow_btn.count() == 0:
                follow_btn = page.locator("[data-testid='follow']")
            if follow_btn.count() == 0:
                raise SystemExit("Follow button not found on this page (maybe already following, or UI changed).")
            follow_btn.first.click()
            page.wait_for_timeout(1200)

        # Reply
        if DO_REPLY:
            if not REPLY_TEXT:
                raise SystemExit("Set REPLY_TEXT env var to the reply you want to post.")

            reply_btn = page.locator("[data-testid='reply']")
            if reply_btn.count() == 0:
                raise SystemExit("Reply button not found.")
            reply_btn.first.click()
            page.wait_for_timeout(800)

            textbox = page.locator("[data-testid='tweetTextarea_0']")
            textbox.wait_for(timeout=15000)
            textbox.click()
            textbox.fill(REPLY_TEXT)

            wait_enter("About to post the reply. Last chance to cancel.")

            send_btn = page.locator("[data-testid='tweetButtonInline']")
            if send_btn.count() == 0:
                send_btn = page.locator("[data-testid='tweetButton']")
            send_btn.first.click()
            page.wait_for_timeout(2000)

        print("\nDone. Leaving browser open for 15 seconds so you can verify.")
        time.sleep(15)

        ctx.close()
        browser.close()

if __name__ == "__main__":
    main()
