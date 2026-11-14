"""
BLS Algeria Booking Automation
Entry point: composes all services and runs the booking lifecycle.
"""

import asyncio
from src.config.settings import Settings
from src.core.browser import BrowserFactory
from src.core.state_machine import BookingState
from src.services.auth_service import AuthService
from src.services.booking_service import BookingService
from src.services.verification_service import VerificationService
from src.services.audit_service import AuditService
from src.utils.logger import get_logger

logger = get_logger(__name__)


async def run() -> None:
    settings = Settings()
    state = BookingState.UNAUTHENTICATED

    logger.info("=== BLS Algeria Bot Starting ===")

    async with BrowserFactory(settings) as (browser, context, page):

        # ── Phase 1: Authentication ──────────────────────────────────────────
        auth = AuthService(page, context, settings)
        state = await auth.ensure_authenticated(state)
        if state != BookingState.AUTHENTICATED:
            logger.error("Authentication failed. Aborting.")
            return

        # ── Phase 2: Slot Discovery & Locking ───────────────────────────────
        booking = BookingService(page, settings)
        state = await booking.select_center_and_category(state)
        state = await booking.poll_until_slot_locked(state)
        if state != BookingState.SLOT_LOCKED:
            logger.warning("No slot was locked. Session ended.")
            return

        # ── Phase 3: Compliant Identity Verification (Human-in-the-loop) ────
        verification = VerificationService(page, context, settings)
        state = await verification.run_verification_flow(state)
        if state != BookingState.PENDING_CONFIRMATION:
            logger.error("Verification not completed. Aborting.")
            return

        # ── Phase 4: Final Booking Confirmation ─────────────────────────────
        audit = AuditService(page, settings)
        state = await audit.confirm_and_record(state)

        if state == BookingState.COMPLETED:
            logger.info("Booking completed successfully.")
        else:
            logger.warning("Booking ended without confirmed completion.")


if __name__ == "__main__":
    asyncio.run(run())
