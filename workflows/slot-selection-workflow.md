# Slot Selection & Monitoring Workflow

## 1. Overview
Automates navigation through visa category selection, visa application center (VAC) choice (e.g., Algiers, Oran), appointment type, and monitoring available appointment calendar slots.

## 2. Target Endpoints & URLs
- **Appointment Booking Entry:** `https://algeria.blsspainglobal.com/Global/bls/VisaTypeVerification`
- **Appointment Scheduling Page:** `https://algeria.blsspainglobal.com/Global/appointment/index`

## 3. DOM Selectors & Locators
| Field / Action | Primary Selector | Alternative Selector | Description |
|---|---|---|---|
| Center Selection | `select[name="Center"]` | `#Center`, `select#center` | Dropdown for VAC location (e.g., Oran, Algiers) |
| Category Selection | `select[name="Category"]` | `#Category`, `select#category` | Appointment category (Normal, Premium) |
| Visa Type Dropdown | `select[name="VisaType"]` | `#VisaType` | Specific visa type (e.g., Tourist, Business) |
| Submit Criteria Button | `button:has-text("Continue")` | `#btnContinue`, `input[value="Continue"]` | Proceeds to calendar slot view |
| Calendar Container | `.calendar-wrapper` | `#appointmentDateCalendar`, `.datepicker` | Interactive appointment date grid |
| Available Day Cells | `td.day.available` | `td:not(.disabled):not(.booked)` | Clickable open appointment dates |
| Time Slot Radio/Pill | `input[name="TimeSlot"]` | `.time-slot-item:not(.disabled)` | Specific appointment hour selection |
| Lock Slot Button | `button:has-text("Book Now")` | `#btnBookAppointment` | Reserves slot for verification stage |

## 4. Execution Sequence
```mermaid
sequenceDiagram
    participant Bot as Playwright Engine
    participant Portal as BLS Portal

    Bot->>Portal: Load VisaTypeVerification
    Bot->>Portal: Select Center (e.g., Oran / Algiers)
    Bot->>Portal: Select Category & Visa Type
    Bot->>Portal: Click Continue
    Portal-->>Bot: Render Calendar View
    loop Slot Polling (Jittered Interval)
        Bot->>Portal: Inspect Available Date Cells
        alt Open Slot Detected
            Bot->>Portal: Click Available Date Cell
            Bot->>Portal: Select First Matching Time Slot
            Bot->>Portal: Click "Book Now" / Reserve
            Portal-->>Bot: Advance to Verification & Details Form
        else No Slots Found
            Bot->>Bot: Sleep with jitter (e.g., 30s - 60s)
            Bot->>Portal: Refresh calendar view or re-query
        end
    end
```

## 5. Resilient Polling & Anti-Duplication
- **Jittered Backoff:** Never poll at fixed intervals. Use a randomized interval (e.g., $35\text{s} \pm 10\text{s}$) to adhere to acceptable use.
- **Race Condition Prevention:** Maintain an internal lock flag `is_slot_locking = True` so multiple background queries do not attempt concurrent reservations on the same session.
