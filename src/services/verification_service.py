"""
VerificationService — compliant human-in-the-loop selfie verification handler.

COMPLIANCE MANDATE:
  - This module does NOT spoof, mock, or inject fake video into the camera stream.
  - It uses the real, physical webcam attached to the user's device.
  - Camera permissions are granted legitimately via Playwright's context.grant_permissions().
  - The user is prompted to position themselves and must actively approve the capture.
  - No biometric data is processed, stored, or transmitted by this bot — it passes
    control entirely to the official portal's verification interface.
"""

from playwright.async_api import Page, BrowserContext
from src.config.settings import Settings
from src.core.state_machine import BookingState, transition
from src.utils.logger import get_logger
from src.utils.helpers import safe_wait

logger = get_logger(__name__)

# ── Selectors ──────────────────────────────────────────────────────────────
SEL_START_CAMERA   = 'button:has-text("Start Camera")'
SEL_VIDEO_STREAM   = 'video'                            # Live webcam viewport
SEL_CAPTURE_BTN    = 'button:has-text("Capture")'
SEL_PREVIEW_IMG    = 'canvas, img.captured-preview'     # Rendered snapshot
SEL_SUBMIT_SELFIE  = 'button:has-text("Confirm")'
SEL_RETAKE_BTN     = 'button:has-text("Retake")'
SEL_ERROR_ALERT    = '.alert-danger, #selfieErrorMsg'
SEL_INSTRUCTIONS   = '.face-feedback-msg, .instruction-banner'

MAX_RETAKE_ATTEMPTS = 5


class VerificationService:
    def __init__(self, page: Page, context: BrowserContext, settings: Settings):
        self.page = page
        self.context = context
        self.settings = settings

    async def run_verification_flow(self, state: BookingState) -> BookingState:
        """
        Orchestrates the full compliant selfie verification sequence.
        The user drives liveness and face capture; this service guides and monitors.
        """
        state = transition(state, BookingState.AWAITING_VERIFICATION)
        logger.info("Entering selfie verification stage.")

        # Ensure camera permission is granted to the browser context
        await self.context.grant_permissions(["camera"])
        logger.info("Camera permission granted to browser context.")

        # Activate camera stream on portal
        started = await self._start_camera()
        if not started:
            logger.error("Failed to start camera stream on portal.")
            return transition(state, BookingState.ABORTED)

        # Guide user through the capture loop
        for attempt in range(1, MAX_RETAKE_ATTEMPTS + 1):
            logger.info(f"Capture attempt {attempt}/{MAX_RETAKE_ATTEMPTS}")

            # Display any portal guidance messages to the user
            await self._relay_portal_instructions()

            # Wait for user to position themselves (human-in-the-loop pause)
            await self._prompt_user_to_position()

            # Trigger capture
            await self._trigger_capture()

            # Check portal validation result
            error = await self._check_capture_error()
            if error:
                logger.warning(f"Capture rejected by portal: {error}")
                if attempt < MAX_RETAKE_ATTEMPTS:
                    logger.info("Initiating retake...")
                    await self._click_retake()
                    continue
                else:
                    logger.error("Max retake attempts reached. Aborting verification.")
                    return transition(state, BookingState.ABORTED)

            # Capture passed — request final user approval before submitting
            approved = await self._request_user_submission_approval()
            if not approved:
                logger.info("User declined selfie submission. Initiating retake.")
                await self._click_retake()
                continue

            # Submit to portal
            submitted = await self._submit_selfie()
            if submitted:
                logger.info("Selfie submitted and accepted by portal.")
                return transition(state, BookingState.PENDING_CONFIRMATION)
            else:
                logger.warning("Submission attempt failed. Retrying...")

        logger.error("Verification flow exhausted all attempts.")
        return transition(state, BookingState.ABORTED)

    # ── Private Helpers ───────────────────────────────────────────────────

    async def _start_camera(self) -> bool:
        """Clicks 'Start Camera' on the portal to initialize the webcam stream."""
        try:
            start_btn = await self.page.query_selector(SEL_START_CAMERA)
            if start_btn:
                await start_btn.click()
                await safe_wait(self.page, 2500)

            # Confirm video element is active
            await self.page.wait_for_selector(SEL_VIDEO_STREAM, timeout=10000)
            logger.info("Webcam video stream active on portal.")
            return True
        except Exception as e:
            logger.error(f"Camera start failed: {e}")
            return False

    async def _relay_portal_instructions(self) -> None:
        """Reads and logs any on-screen guidance text from the portal."""
        try:
            el = await self.page.query_selector(SEL_INSTRUCTIONS)
            if el:
                text = await el.inner_text()
                if text.strip():
                    logger.info(f"[Portal Guidance] {text.strip()}")
                    print(f"\n  📋 Portal instruction: {text.strip()}")
        except Exception:
            pass

    async def _prompt_user_to_position(self) -> None:
        """
        Displays a terminal prompt instructing the user to position their face.
        Waits for the user to press Enter before triggering capture.
        This ensures the human applicant is in control of the moment of capture.
        """
        import asyncio
        loop = asyncio.get_event_loop()
        print(
            "\n"
            "  ┌──────────────────────────────────────────────────────┐\n"
            "  │  SELFIE VERIFICATION — ACTION REQUIRED               │\n"
            "  │                                                      │\n"
            "  │  1. Face the camera directly.                        │\n"
            "  │  2. Ensure good lighting — avoid backlighting.       │\n"
            "  │  3. Keep your face centered in the frame.            │\n"
            "  │  4. Remove glasses or hats if required.              │\n"
            "  │                                                      │\n"
            "  │  Press ENTER when you are ready to capture.          │\n"
            "  └──────────────────────────────────────────────────────┘"
        )
        await loop.run_in_executor(None, input)

    async def _trigger_capture(self) -> None:
        """Clicks the portal's Capture button to take a snapshot."""
        try:
            capture_btn = await self.page.wait_for_selector(SEL_CAPTURE_BTN, timeout=8000)
            await capture_btn.click()
            await safe_wait(self.page, 2000)
            logger.info("Capture triggered.")
        except Exception as e:
            logger.warning(f"Capture button interaction failed: {e}")

    async def _check_capture_error(self) -> str | None:
        """
        Returns the error message text if the portal rejected the capture,
        or None if the capture passed validation.
        """
        try:
            el = await self.page.wait_for_selector(SEL_ERROR_ALERT, timeout=3000)
            if el:
                text = await el.inner_text()
                return text.strip() if text.strip() else None
        except Exception:
            return None

    async def _request_user_submission_approval(self) -> bool:
        """
        Mandatory human gate: user must explicitly approve the captured image
        before it is submitted to the portal.
        """
        import asyncio
        loop = asyncio.get_event_loop()
        print(
            "\n"
            "  ┌──────────────────────────────────────────────────────┐\n"
            "  │  REVIEW YOUR CAPTURED PHOTO                          │\n"
            "  │  Look at the browser window to verify your image.    │\n"
            "  │                                                      │\n"
            "  │  Type  YES  to submit    |  RETAKE  to try again     │\n"
            "  └──────────────────────────────────────────────────────┘"
        )
        answer = await loop.run_in_executor(None, lambda: input("  Your choice: "))
        return answer.strip().upper() == "YES"

    async def _click_retake(self) -> None:
        """Clicks the portal retake button to reset the capture flow."""
        try:
            retake_btn = await self.page.query_selector(SEL_RETAKE_BTN)
            if retake_btn:
                await retake_btn.click()
                await safe_wait(self.page, 1500)
        except Exception as e:
            logger.warning(f"Retake button click failed: {e}")

    async def _submit_selfie(self) -> bool:
        """Clicks the portal's final selfie submission button."""
        try:
            submit_btn = await self.page.wait_for_selector(SEL_SUBMIT_SELFIE, timeout=6000)
            await submit_btn.click()
            await self.page.wait_for_load_state("domcontentloaded")
            logger.info("Selfie submission clicked.")
            return True
        except Exception as e:
            logger.error(f"Selfie submission failed: {e}")
            return False
