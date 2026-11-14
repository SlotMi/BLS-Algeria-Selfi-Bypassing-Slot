# Authentication & Session Management Workflow

## 1. Overview
Handles navigation to the BLS Algeria portal, user credentials entry, multi-factor / email OTP authentication, and persistent session storage to minimize redundant logins.

## 2. Target Endpoints & URLs
- **Base Portal:** `https://algeria.blsspainglobal.com`
- **Login Page:** `https://algeria.blsspainglobal.com/Global/account/login`
- **Dashboard / Application Entry:** `https://algeria.blsspainglobal.com/Global/bls/VisaTypeVerification`

## 3. DOM Selectors & Locators
| Field / Action | Selector / Strategy | Fallback Selector | Description |
|---|---|---|---|
| Email Input | `input[name="Email"]` | `#Email`, `input[type="email"]` | User account email field |
| Password Input | `input[name="Password"]` | `#Password`, `input[type="password"]` | User account password field |
| Login Button | `button[type="submit"]:has-text("Login")` | `#btnSubmit`, `input[value="Login"]` | Form submission trigger |
| OTP Input | `input[name="Otp"]` | `#Otp`, `input[placeholder*="OTP"]` | One-time password prompt |
| OTP Submit | `button:has-text("Verify")` | `#btnVerifyOtp` | OTP confirmation button |
| Session Validation Indicator | `text="Logged in as"` | `a:has-text("Logout")`, `#userDropdown` | Verifies active session |

## 4. Execution Sequence
```mermaid
sequenceDiagram
    participant User
    participant Bot as Playwright Engine
    participant Cache as Storage State (cookies.json)
    participant Portal as BLS Portal

    Bot->>Cache: Check for valid storage_state.json
    alt Session Valid
        Bot->>Portal: Navigate to VisaTypeVerification with cached context
        Portal-->>Bot: Render dashboard (Session active)
    else Session Expired / Missing
        Bot->>Portal: Navigate to /Global/account/login
        Bot->>Portal: Fill Email & Password
        Bot->>Portal: Click Login
        Portal-->>Bot: Render OTP verification prompt
        Bot->>User: Request OTP input via terminal / UI
        User-->>Bot: Provide OTP code
        Bot->>Portal: Fill & Submit OTP
        Portal-->>Bot: Authentication Success
        Bot->>Cache: Save browser context to storage_state.json
    end
```

## 5. Failure & Timeout Modes
- **Invalid Credentials:** Detect explicit validation banner (`.alert-danger`, `text="Invalid credentials"`).
- **Session Expired During Operation:** Catch redirect to `/account/login` and trigger re-auth hook.
- **Rate Limit / Cloudflare Waiting Room:** Implement exponential backoff wait loop with explicit user notice.
