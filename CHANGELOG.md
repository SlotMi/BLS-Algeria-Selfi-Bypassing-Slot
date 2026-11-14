# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [0.2.0] — 2026-11-14 — Phase 2 & 3: Workflow Mapping + Core Python Implementation
### Added
- `workflows/auth-workflow.md`: Full authentication & OTP sequence map with DOM selectors.
- `workflows/slot-selection-workflow.md`: Center/category selection, slot polling strategy.
- `workflows/selfie-verification-workflow.md`: Compliant human-in-the-loop camera capture flow.
- `workflows/confirmation-workflow.md`: Final booking review and audit trail.
- `architecture/python-module-layout.md`: Python `src/` module contract and dependency plan.
- `src/main.py`: Top-level async entry point, composes all services.
- `src/config/settings.py`: Pydantic-validated environment settings loader.
- `src/core/state_machine.py`: `BookingState` enum with legal transition enforcement.
- `src/core/browser.py`: Playwright context factory with session persistence and camera permissions.
- `src/services/auth_service.py`: Login, session-check, OTP flow (user-entered only).
- `src/services/booking_service.py`: Slot polling with jitter, race-condition guard, and reservation logic.
- `src/services/verification_service.py`: Compliant real-webcam selfie flow with user approval gates.
- `src/services/audit_service.py`: Booking confirmation extraction, screenshot receipt, mandatory user sign-off.
- `src/utils/logger.py`: Rotating file + console structured logger.
- `src/utils/helpers.py`: `safe_wait`, `retry_async`, `retry_sync` utilities.
- `requirements.txt`: Minimal dependency manifest (`playwright`, `pydantic`, `python-dotenv`).
- `config/.env.example`: Environment variable template.

## [Unreleased]
### Added
- Created `AGENTS.md` specifying core operational constraints, debugging protocols, and verification boundaries.
- Initialized documentation and workspace hierarchy (`docs/`, `planning/`, `architecture/`, `workflows/`, `debugging/`, `testing/`, `config/`, `logs/`, `reports/`).
- Initialized top-level tracking files: `README.md`, `PROJECT_STATUS.md`, `CHANGELOG.md`, `TASKS.md`, and `planning/CURRENT-ISSUES.md`.
- Formulated compliant architecture blueprint and step-by-step roadmap.
