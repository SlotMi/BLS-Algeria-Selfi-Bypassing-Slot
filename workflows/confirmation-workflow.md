# Booking Confirmation & Audit Workflow

## 1. Overview
The final checkout step requires verifying applicant information, passport details, selected appointment date/time, and fees. To prevent inadvertent errors, user confirmation is mandatory before triggering the final submission.

## 2. Target Endpoints & URLs
- **Summary & Payment/Confirmation Page:** `https://algeria.blsspainglobal.com/Global/appointment/Confirmation`

## 3. DOM Selectors & Locators
| Field / Action | Primary Selector | Alternative Selector | Description |
|---|---|---|---|
| Applicant Name | `.applicant-name` | `td:has-text("Name") + td` | Verified primary applicant name |
| Passport Number | `.applicant-passport` | `td:has-text("Passport") + td` | Passport reference |
| Center & Date | `.appointment-details` | `td:has-text("Date") + td` | Confirmed date and center location |
| Total Fee Summary | `.fee-summary` | `span.total-amount` | Service fee breakdown |
| Final Submit Trigger | `button:has-text("Confirm Booking")` | `#btnFinalSubmit` | Submits the appointment request |
| Confirmation Number | `.booking-reference-number` | `h3:has-text("Reference No")` | Official confirmed booking ID |

## 4. Execution Sequence
```mermaid
sequenceDiagram
    participant User
    participant Bot as Playwright Engine
    participant Portal as BLS Portal
    participant Reports as Local Audit Storage

    Bot->>Portal: Extract Applicant Details & Appointment Summary
    Bot->>User: Display summary modal / CLI confirmation prompt
    Note over User,Bot: User reviews all details for accuracy
    alt User Confirms Submission
        User->>Bot: Approves final booking
        Bot->>Portal: Click "Confirm Booking"
        Portal-->>Bot: Display Official Confirmation Page
        Bot->>Portal: Extract Reference Number & Appointment PDF
        Bot->>Reports: Save confirmation receipt & screenshot in reports/
        Bot->>User: Notify booking success with official reference number
    else User Rejects / Aborts
        User->>Bot: Cancel request
        Bot->>Portal: Abandon slot safely
        Bot->>User: Log operation cancelled by user
    end
```

## 5. Audit & Compliance Recording
- Every completed or cancelled booking creates an entry in `reports/` with:
  - Timestamp
  - Portal Reference Number
  - Timestamped screenshot of the final official confirmation page
  - Complete execution log trace
