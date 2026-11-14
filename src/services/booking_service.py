"""
BookingService — handles appointment center/category selection,
calendar monitoring, and slot reservation with race-condition protection.
"""

import asyncio
import random
from playwright.async_api import Page
from src.config.settings import Settings
from src.core.state_machine import BookingState, transition
from src.utils.logger import get_logger
from src.utils.helpers import safe_wait, retry_async

logger = get_logger(__name__)

# ── Selectors ──────────────────────────────────────────────────────────────
SEL_CENTER_SELECT   = 'select[name="Center"]'
SEL_CATEGORY_SELECT = 'select[name="Category"]'
SEL_VISA_TYPE       = 'select[name="VisaType"]'
SEL_CONTINUE_BTN    = 'button:has-text("Continue")'
SEL_AVAILABLE_DAY   = 'td.day.available:not(.disabled)'
SEL_TIME_SLOT       = 'input[name="TimeSlot"]:not([disabled])'
SEL_BOOK_BTN        = 'button:has-text("Book Now")'
SEL_NO_SLOTS_MSG    = 'text="No appointments available"'


class BookingService:
    def __init__(self, page: Page, settings: Settings):
        self.page = page
        self.settings = settings
        self._is_locking = False          # Race condition guard

    async def select_center_and_category(self, state: BookingState) -> BookingState:
        """Navigates form: Center → Category → Visa Type → Continue."""
        logger.info(f"Selecting center: {self.settings.center}, category: {self.settings.category}")
        await self.page.goto(self.settings.appointment_url, wait_until="domcontentloaded")
        await safe_wait(self.page, 2000)

        try:
            await self.page.select_option(SEL_CENTER_SELECT, label=self.settings.center)
            await safe_wait(self.page, 800)
            await self.page.select_option(SEL_CATEGORY_SELECT, label=self.settings.category)
            await safe_wait(self.page, 800)
            await self.page.select_option(SEL_VISA_TYPE, label=self.settings.visa_type)
            await safe_wait(self.page, 800)
            await self.page.click(SEL_CONTINUE_BTN)
            await self.page.wait_for_load_state("domcontentloaded")
            logger.info("Center and category selection complete.")
            return transition(state, BookingState.CENTER_SELECTED)
        except Exception as e:
            logger.error(f"Center/category selection failed: {e}")
            return transition(state, BookingState.ABORTED)

    async def poll_until_slot_locked(self, state: BookingState) -> BookingState:
        """
        Polls the calendar at jittered intervals until an open slot is found and locked.
        Race-condition guard: only one reservation attempt runs at a time.
        """
        state = transition(state, BookingState.MONITORING_SLOTS)
        logger.info("Starting slot polling loop...")

        while True:
            if self._is_locking:
                logger.debug("Lock already in progress, skipping this poll cycle.")
                await asyncio.sleep(5)
                continue

            try:
                slots_found = await self._check_and_lock_slot()
                if slots_found:
                    return transition(state, BookingState.SLOT_LOCKED)
            except Exception as e:
                logger.warning(f"Slot check error (will retry): {e}")

            interval = random.uniform(
                self.settings.poll_interval_min,
                self.settings.poll_interval_max
            )
            logger.info(f"No slot available. Retrying in {interval:.1f}s...")
            await asyncio.sleep(interval)

            # Refresh calendar
            await retry_async(lambda: self.page.reload(wait_until="domcontentloaded"), attempts=3)

    async def _check_and_lock_slot(self) -> bool:
        """
        Looks for an available calendar cell; if found, clicks it,
        selects first available time slot, and clicks Book Now.
        Returns True if a slot was successfully locked.
        """
        # Check if no-slot message is visible
        no_slots = await self.page.query_selector(SEL_NO_SLOTS_MSG)
        if no_slots:
            return False

        # Check for available day cells
        available_day = await self.page.query_selector(SEL_AVAILABLE_DAY)
        if not available_day:
            return False

        logger.info("Available date slot detected! Attempting to lock...")
        self._is_locking = True
        try:
            await available_day.click()
            await safe_wait(self.page, 1500)

            time_slot = await self.page.query_selector(SEL_TIME_SLOT)
            if not time_slot:
                logger.warning("Available day clicked but no time slot found.")
                return False

            await time_slot.click()
            await safe_wait(self.page, 800)

            book_btn = await self.page.query_selector(SEL_BOOK_BTN)
            if not book_btn:
                logger.error("Book Now button not found after slot selection.")
                return False

            await book_btn.click()
            await self.page.wait_for_load_state("domcontentloaded")
            logger.info("Slot successfully locked. Advancing to verification.")
            return True
        finally:
            self._is_locking = False
