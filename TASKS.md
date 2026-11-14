# Project Tasks

## Phase 0: Project Setup & Baseline Documentation
- [x] Create `AGENTS.md` operational guide.
- [x] Initialize folder structure (`docs/`, `planning/`, `architecture/`, `workflows/`, `debugging/`, `testing/`, `config/`, `logs/`, `reports/`).
- [x] Create operational documents (`README.md`, `PROJECT_STATUS.md`, `CHANGELOG.md`, `TASKS.md`, `planning/CURRENT-ISSUES.md`).
- [x] Define high-level architecture blueprint and execution roadmap.

## Phase 1: Environment & Tooling Selection
- [x] Align on core runtime and browser automation engine (Selected: Python with Playwright).
- [ ] Establish virtual environment setup and minimal dependencies (`playwright`, `pydantic`, `python-dotenv`).
- [ ] Define configuration schemas (`config/default.env`, `config/settings.json.example`).
- [ ] Setup structured logging and telemetry pipeline.

## Phase 2: Workflow Mapping & Selector Catalog
- [x] Map portal entry, login flow, and session persistence (`workflows/auth-workflow.md`).
- [x] Document appointment category selection, center choice, and slot checking workflows (`workflows/slot-selection-workflow.md`).
- [x] Document legitimate selfie verification steps, camera permissions, and frame compliance checks (`workflows/selfie-verification-workflow.md`).
- [x] Document final booking submission and official confirmation extraction (`workflows/confirmation-workflow.md`).

## Phase 3: Core Implementation (Pending Approval)
- [ ] Create `src/` directory layout (`src/config/`, `src/core/`, `src/services/`, `src/utils/`).
- [ ] Implement Session & State Manager (`src/services/session_manager.py`).
- [ ] Implement Portal Automation Engine (`src/core/browser.py`, `src/services/booking_service.py`).
- [ ] Implement Compliant Selfie & Camera Capture Interface (`src/services/verification_service.py`).
- [ ] Implement Notification & Confirmation Dispatcher (`src/services/audit_service.py`).

## Phase 4: Testing & Hardening
- [ ] Unit tests for configuration, state machine transitions, and frame validation.
- [ ] Integration tests using mock portal servers.
- [ ] Network failure and timeout recovery validation.
