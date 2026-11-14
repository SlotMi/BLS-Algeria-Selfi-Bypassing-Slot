"""
BrowserFactory — creates and manages a Playwright browser context with
persistent session state and camera permissions for compliant verification.
"""

from __future__ import annotations
import asyncio
from pathlib import Path
from contextlib import asynccontextmanager
from playwright.async_api import async_playwright, Browser, BrowserContext, Page
from src.config.settings import Settings
from src.utils.logger import get_logger

logger = get_logger(__name__)


@asynccontextmanager
async def BrowserFactory(settings: Settings):
    """
    Async context manager that yields (browser, context, page).
    - Loads existing storage_state (cookies/session) if present.
    - Grants 'camera' permission for compliant selfie verification flow.
    - Saves updated storage_state on clean exit.
    """
    session_path = Path(settings.session_state_path)

    async with async_playwright() as pw:
        browser: Browser = await pw.chromium.launch(
            headless=False,          # Visible browser — no headless bypass of verification
            slow_mo=120,             # Human-readable pacing
            args=["--use-fake-ui-for-media-stream=false"]  # Ensures real camera prompts
        )

        context_kwargs: dict = {
            "permissions": ["camera"],         # Legitimate camera grant
            "viewport": {"width": 1280, "height": 800},
        }

        # Load cached session if available
        if session_path.exists():
            logger.info(f"Loading cached session from: {session_path}")
            context_kwargs["storage_state"] = str(session_path)

        context: BrowserContext = await browser.new_context(**context_kwargs)
        page: Page = await context.new_page()

        # Attach console and page-error listeners for diagnostics
        page.on("console", lambda msg: logger.debug(f"[BROWSER CONSOLE] {msg.type}: {msg.text}"))
        page.on("pageerror", lambda err: logger.error(f"[PAGE ERROR] {err}"))

        try:
            yield browser, context, page
        finally:
            # Persist session on clean exit
            session_path.parent.mkdir(parents=True, exist_ok=True)
            await context.storage_state(path=str(session_path))
            logger.info(f"Session state saved to: {session_path}")
            await context.close()
            await browser.close()
