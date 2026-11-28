"""Capture each compiled Flutter app at a phone viewport using CDP + Playwright.

The browser runs in normal GUI mode (headless mode hangs with CanvasKit here);
Playwright attaches over the debugging port, sets a 430x932 viewport and saves
the page screenshot without browser chrome.
"""

import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = Path(__file__).resolve().parent.parent
LABS = [
    ("Flutter_TP1", 8131),
    ("Flutter_TP2", 8132),
    ("Flutter_TP3", 8133),
    ("FLutter_TP3_RestApi", 8134),
    ("Flutter_TP4", 8135),
    ("Flutter_TP5", 8136),
    ("Flutter_Lab4", 8137),
]
OUT = BASE / "screenshots" / "phone"
OUT.mkdir(parents=True, exist_ok=True)
WIDTH, HEIGHT = 430, 932


def wait_for_cdp(port: int, seconds: int = 30) -> bool:
    deadline = time.time() + seconds
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/version", timeout=1) as r:
                if r.status == 200:
                    return True
        except Exception:
            time.sleep(0.5)
    return False


def capture(lab: str, port: int) -> None:
    web = BASE / "repos" / lab / "build" / "web"
    if not web.exists():
        print(f"{lab}: no web build")
        return
    server = subprocess.Popen(
        [sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"],
        cwd=web, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    browser = subprocess.Popen(
        [
            "brave",
            f"--app=http://127.0.0.1:{port}",
            f"--remote-debugging-port={port + 1}",
            f"--user-data-dir=/tmp/opencode/phone_{lab}",
            "--no-first-run",
            "--no-default-browser-check",
            f"--window-size={WIDTH},{HEIGHT}",
        ],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    try:
        if not wait_for_cdp(port + 1):
            print(f"{lab}: CDP not ready")
            return
        with sync_playwright() as pw:
            browser_cdp = pw.chromium.connect_over_cdp(f"http://127.0.0.1:{port + 1}")
            context = browser_cdp.contexts[0]
            page = context.pages[0] if context.pages else context.new_page()
            page.set_viewport_size({"width": WIDTH, "height": HEIGHT})
            page.goto(f"http://127.0.0.1:{port}", wait_until="load")
            # Flutter CanvasKit needs time to compile and paint the first frame.
            page.wait_for_timeout(12000)

            # Demonstrate the two interactive labs with a real user action.
            if lab == "Flutter_TP1":
                page.mouse.click(WIDTH // 2, 216)
                page.keyboard.type("10")
                page.wait_for_timeout(800)
                page.mouse.click(WIDTH // 2, 718)
                page.wait_for_timeout(1500)
            elif lab == "Flutter_TP2":
                page.mouse.click(WIDTH // 2, 140)
                page.keyboard.type("Buy milk")
                page.wait_for_timeout(500)
                page.mouse.click(WIDTH - 60, HEIGHT - 80)
                page.wait_for_timeout(1200)

            target = OUT / f"{lab}.png"
            try:
                page.screenshot(path=str(target), timeout=60000,
                                animations="disabled", caret="hide")
                print(f"{lab}: wrote {target.name} ({target.stat().st_size} bytes)")
            except Exception as error:
                print(f"{lab}: screenshot failed: {str(error)[:160]}")
            browser_cdp.close()
    finally:
        browser.terminate()
        server.terminate()
        try:
            browser.wait(timeout=10)
            server.wait(timeout=10)
        except Exception:
            browser.kill()
            server.kill()
        time.sleep(1)


selected = sys.argv[1:] or [name for name, _ in LABS]
for name, number in LABS:
    if name in selected:
        capture(name, number)
