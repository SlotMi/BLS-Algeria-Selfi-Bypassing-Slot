"""
AuditService — extracts official booking confirmation, saves receipt screenshot
and structured log entry. Final submit requires explicit user confirmation.
"""

import asyncio
from datetime import datetime
from pathlib import Path
from playwright.async_api import Page
from src.config.settings import Settings
from src.core.state_machine import BookingState, transition
from src.utils.logger import get_logger
from src.utils.helpers import safe_wait

logger = get_logger(__name__)

# ── Selectors ──────────────────────────────────────────────────────────────
SEL_APPLICANT_NAME  = '.applicant-name'
SEL_PASSPORT        = '.applicant-passport'
SEL_APPT_DETAILS    = '.appointment-details'
SEL_FEE_SUMMARY     = '.fee-summary, span.total-amount'
SEL_FINAL_SUBMIT    = 'button:has-text("Confirm Booking")'
SEL_REF_NUMBER      = '.booking-reference-number, h3:has-text("Reference")'


class AuditService:
    def __init__(self, page: Page, settings: Settings):
        self.page = page
        self.settings = settings
        self.reports_dir = Path(settings.reports_dir)
        self.reports_dir.mkdir(parents=True, exist_ok=True)

    async def confirm_and_record(self, state: BookingState) -> BookingState:
        """
        Extracts booking summary, presents it to the user for review,
        and upon approval submits the final booking.
        """
        logger.info("Extracting booking summary for user review.")
        summary = await self._extract_summary()
        self._display_summary(summary)

        # ── Human confirmation gate ───────────────────────────────────────
        loop = asyncio.get_event_loop()
        print(
            "\n"
            "  ┌──────────────────────────────────────────────────────┐\n"
            "  │  FINAL BOOKING REVIEW                                │\n"
            "  │  Please verify all details above in the browser.     │\n"
            "  │                                                      │\n"
            "  │  Type  CONFIRM  to submit booking                    │\n"
            "  │  Type  CANCEL   to abort without submitting          │\n"
            "  └──────────────────────────────────────────────────────┘"
        )
        answer = await loop.run_in_executor(None, lambda: input("  Your choice: "))

        if answer.strip().upper() != "CONFIRM":
            logger.info("User cancelled final booking submission.")
            return transition(state, BookingState.ABORTED)

        # ── Submit ────────────────────────────────────────────────────────
        try:
            submit_btn = await self.page.wait_for_selector(SEL_FINAL_SUBMIT, timeout=8000)
            await submit_btn.click()
            await self.page.wait_for_load_state("domcontentloaded")
            await safe_wait(self.page, 2000)
        except Exception as e:
            logger.error(f"Final submit failed: {e}")
            return transition(state, BookingState.ABORTED)

        # ── Extract & record confirmation ─────────────────────────────────
        ref_number = await self._extract_reference_number()
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        receipt_path = self.reports_dir / f"booking_{timestamp}.png"

        await self.page.screenshot(path=str(receipt_path), full_page=True)
        logger.info(f"Confirmation screenshot saved: {receipt_path}")

        if ref_number:
            logger.info(f"Booking confirmed. Reference: {ref_number}")
            print(f"\n  ✅ Booking Confirmed! Reference No: {ref_number}")
            print(f"  📄 Receipt saved: {receipt_path}\n")
        else:
            logger.warning("Booking submitted but no reference number extracted. Check screenshot.")

        return transition(state, BookingState.COMPLETED)

    # ── Private Helpers ───────────────────────────────────────────────────

    async def _extract_summary(self) -> dict:
        """Scrapes booking summary fields from the confirmation/review page."""
        summary = {}
        fields = {
            "applicant":   SEL_APPLICANT_NAME,
            "passport":    SEL_PASSPORT,
            "appointment": SEL_APPT_DETAILS,
            "fee":         SEL_FEE_SUMMARY,
        }
        for key, sel in fields.items():
            try:
                el = await self.page.query_selector(sel)
                summary[key] = (await el.inner_text()).strip() if el else "N/A"
            except Exception:
                summary[key] = "N/A"
        return summary

    def _display_summary(self, summary: dict) -> None:
        print(
            f"\n"
            f"  ┌──────────────────────────────────────────────────────┐\n"
            f"  │  BOOKING SUMMARY                                     │\n"
            f"  ├──────────────────────────────────────────────────────┤\n"
            f"  │  Applicant   : {summary.get('applicant','N/A'):<36}│\n"
            f"  │  Passport    : {summary.get('passport','N/A'):<36}│\n"
            f"  │  Appointment : {summary.get('appointment','N/A'):<36}│\n"
            f"  │  Fees        : {summary.get('fee','N/A'):<36}│\n"
            f"  └──────────────────────────────────────────────────────┘"
        )

    async def _extract_reference_number(self) -> str | None:
        try:
            el = await self.page.wait_for_selector(SEL_REF_NUMBER, timeout=6000)
            if el:
                text = await el.inner_text()
                return text.strip()
        except Exception:
            return None
