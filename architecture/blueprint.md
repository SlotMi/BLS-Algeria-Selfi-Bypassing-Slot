# System Architecture Blueprint

## 1. System Overview
The automation platform coordinates portal navigation, session management, slot discovery, compliant verification handling, and user confirmations.

```mermaid
flowchart TD
    subgraph Client Application
        Config[Configuration & Profiles] --> Core[Automation Controller]
        Core --> StateMgr[Session & State Manager]
        Core --> BrowserEngine[Browser Automation Engine]
        Core --> UILoop[Interactive Verification & Camera Interface]
        Core --> Logger[Structured Telemetry & Logger]
    end

    subgraph Portal Interaction
        BrowserEngine --> Portal[Official BLS Portal]
        Portal --> Auth[Authentication & 2FA]
        Portal --> Category[Service & Center Selection]
        Portal --> SlotEngine[Slot Polling & Locking]
        Portal --> VerificationStep[Identity & Live Selfie Verification]
        Portal --> BookingSummary[Booking Confirmation]
    end

    UILoop <--> VerificationStep
    BrowserEngine --> StateMgr
```

---

## 2. Core Architectural Components

### A. Automation Controller & State Engine
- **Role:** Drives sequential execution through well-defined lifecycle states (`UNAUTHENTICATED`, `AUTHENTICATED`, `MONITORING_SLOTS`, `SLOT_LOCKED`, `AWAITING_VERIFICATION`, `PENDING_CONFIRMATION`, `COMPLETED`).
- **Resilience:** Implements exponential backoff, connection retry budgets, and idempotent recovery from disconnections or session dropouts.

### B. Browser Engine & Selector Abstraction Layer
- **Role:** Encapsulates page interactions using resilient locator strategies (e.g., text-anchored locators, accessibility IDs, role-based selectors).
- **DOM Guard:** Detects dynamic layout mutations and raises explicit diagnostic events rather than failing silently.

### C. Compliant Verification & Camera Capture Interface
- **Role:** Manages camera device permissions, handles browser media streams, assists user in framing compliant selfies, and validates image standards.
- **Safety Boundary:** Operates strictly within browser-supported `getUserMedia` / WebRTC interfaces. Does not spoof device hardware or mock biometric inputs. If the portal requires live interactive presence, prompts the user to verify live on camera.

### D. Human-in-the-Loop Confirmation Gate
- **Role:** Ensures the user reviews slot dates, applicant details, and fee summaries prior to finalizing checkout or submission.

---

## 3. Workflow Step-by-Step Roadmap

| Phase | Milestone | Objective & Deliverables | Compliance & Safety Guardrails |
|---|---|---|---|
| **Phase 1** | Project Setup & Runtime | Align runtime environment (Node/Python), setup linting, configuration schema, and structured logging. | Credentials stored exclusively in local environment files (`.env`). |
| **Phase 2** | Session & Auth Workflow | Implement login navigation, OTP/2FA wait loops, and persistent session cookie storage. | No automated OTP interception; user provides OTP input safely. |
| **Phase 3** | Slot Discovery & Selection | Implement center choice, appointment category selection, and non-aggressive slot polling. | Strict rate-limiting to prevent portal flooding or IP blocks. |
| **Phase 4** | Compliant Selfie Verification | Support real webcam streaming, video frame quality checks (lighting, format, dimensions), and capture retry handling. | Strict compliance: real camera stream, real user capture, no biometric tampering. |
| **Phase 5** | Booking Confirmation & Audit | Display review screen, capture official booking reference, generate PDF/screenshot audit. | Mandatory user confirmation before final slot commitment. |
