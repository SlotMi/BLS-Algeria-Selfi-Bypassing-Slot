# BLS Algeria Automation — Python Module Architecture

## Proposed `src/` Layout

```
src/
├── __init__.py
├── main.py                        # Entry point: wires all services, runs the lifecycle
├── config/
│   ├── __init__.py
│   └── settings.py                # Loads .env, validates settings via Pydantic
├── core/
│   ├── __init__.py
│   ├── browser.py                 # Playwright browser/context factory, session handling
│   └── state_machine.py           # BookingState enum + lifecycle transition guard
├── services/
│   ├── __init__.py
│   ├── auth_service.py            # Login, OTP prompt, session persistence
│   ├── booking_service.py         # Center/category selection, slot polling & locking
│   ├── verification_service.py    # Compliant webcam capture flow (human-in-the-loop)
│   └── audit_service.py           # Confirmation extraction, receipt screenshot, log entry
└── utils/
    ├── __init__.py
    ├── logger.py                  # Structured rotating file + console logger
    └── helpers.py                 # Jittered sleep, retry decorator, timestamp utils
```

## Dependency Plan
| Package | Purpose | Why Required |
|---|---|---|
| `playwright` | Browser automation | Core engine for all portal interactions |
| `python-dotenv` | Config loading | Reads `.env` credentials without hardcoding |
| `pydantic` | Settings validation | Strict type-safe configuration contract |

No other third-party dependencies are required. All above are minimal and directly necessary.

## Install Command (after venv setup)
```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install playwright python-dotenv pydantic
playwright install chromium
```
