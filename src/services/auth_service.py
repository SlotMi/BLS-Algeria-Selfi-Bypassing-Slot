"""
AuthService — handles login, OTP, and session validation.
Credentials are read from environment only. OTP is always entered by the user.
"""

from playwright.async_api import Page, BrowserContext
from src.config.settings import Settings
from src.core.state_machine import BookingState, transition
from src.utils.logger import get_logger
from src.utils.helpers import safe_wait

logger = get_logger(__name__)

# ── Selectors ──────────────────────────────────────────────────────────────
SEL_EMAIL        = 'input[name="Email"]'
SEL_PASSWORD     = 'input[name="Password"]'
SEL_LOGIN_BTN    = 'button[type="submit"]'
SEL_OTP_INPUT    = 'input[name="Otp"]'
SEL_OTP_SUBMIT   = 'button:has-text("Verify")'
SEL_SESSION_OK   = 'a:has-text("Logout")'
SEL_ERROR_BANNER = '.alert-danger'


class AuthService:
    def __init__(self, page: Page, context: BrowserContext, settings: Settings):
        self.page = page
        self.context = context
        self.settings = settings

    async def ensure_authenticated(self, state: BookingState) -> BookingState:
        """
        Checks for an active session. If valid, returns AUTHENTICATED.
        Otherwise performs full login + OTP flow.
        """
        logger.info("Checking session validity...")
        await self.page.goto(self.settings.appointment_url, wait_until="domcontentloaded")
        await safe_wait(self.page, 2000)

        if await self._is_session_active():
            logger.info("Existing session is valid.")
            return transition(state, BookingState.AUTHENTICATED)

        logger.info("No active session. Starting login flow...")
        return await self._login(state)

    async def _is_session_active(self) -> bool:
        """Returns True if a Logout link is present (session is live)."""
        try:
            await self.page.wait_for_selector(SEL_SESSION_OK, timeout=4000)
            return True
        except Exception:
            return False

    async def _login(self, state: BookingState) -> BookingState:
        """Performs credential entry and OTP verification."""
        await self.page.goto(self.settings.login_url, wait_until="domcontentloaded")

        # Fill credentials
        await self.page.fill(SEL_EMAIL, self.settings.bls_email)
        await self.page.fill(SEL_PASSWORD, self.settings.bls_password)
        await self.page.click(SEL_LOGIN_BTN)
        await safe_wait(self.page, 3000)

        # Detect login errors
        if await self._has_error():
            logger.error("Login failed: invalid credentials or account issue.")
            return transition(state, BookingState.ABORTED)

        # OTP Flow — always entered by the human user
        otp_present = await self._otp_prompt_visible()
        if otp_present:
            logger.info("OTP screen detected.")
            otp_code = await self._prompt_user_for_otp()
            if not otp_code:
                logger.error("No OTP provided. Aborting.")
                return transition(state, BookingState.ABORTED)

            await self.page.fill(SEL_OTP_INPUT, otp_code.strip())
            await self.page.click(SEL_OTP_SUBMIT)
            await safe_wait(self.page, 3000)

            if await self._has_error():
                logger.error("OTP verification failed.")
                return transition(state, BookingState.ABORTED)

        if await self._is_session_active():
            logger.info("Login successful.")
            return transition(state, BookingState.AUTHENTICATED)

        logger.error("Post-login session check failed.")
        return transition(state, BookingState.ABORTED)

    async def _otp_prompt_visible(self) -> bool:
        try:
            await self.page.wait_for_selector(SEL_OTP_INPUT, timeout=5000)
            return True
        except Exception:
            return False

    async def _has_error(self) -> bool:
        try:
            await self.page.wait_for_selector(SEL_ERROR_BANNER, timeout=2500)
            text = await self.page.inner_text(SEL_ERROR_BANNER)
            logger.warning(f"Portal error banner: {text.strip()}")
            return True
        except Exception:
            return False

    async def _prompt_user_for_otp(self) -> str:
        """
        Prompts the user to enter OTP securely via terminal.
        Never intercepts, reads, or auto-fills OTP from email/SMS.
        """
        import asyncio
        loop = asyncio.get_event_loop()
        otp = await loop.run_in_executor(
            None,
            lambda: input("\n[ACTION REQUIRED] Enter the OTP sent to your email/phone: ")
        )
        return otp
