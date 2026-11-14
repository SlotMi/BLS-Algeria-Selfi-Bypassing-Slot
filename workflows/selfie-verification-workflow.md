# Compliant Selfie & Verification Workflow

## 1. Overview & Compliance Mandate
The selfie and identity verification stage is required by the official portal to ensure legitimate, human applicant presence. 
**Compliance Boundaries:**
- **Zero Spoofing / No Virtual Mock Biometrics:** Under no circumstances does this automation tamper with biometric models, bypass camera challenges, or inject fake media into camera streams.
- **Hardware Integration:** The system requests access to the user's legitimate local webcam (`getUserMedia` in browser context) or displays an interactive review interface so the human applicant can position themselves, satisfy live liveness/framing checks, and approve the capture.

## 2. Target Endpoints & Interactive Components
- **Verification View:** `https://algeria.blsspainglobal.com/Global/appointment/SelfieVerification` (or modal within appointment form)
- **Video Viewport Element:** `video#videoPlayer`, `video.webcam-stream`
- **Capture Trigger:** `button#btnCapture`, `button:has-text("Take Photo")`
- **Retake / Confirm Controls:** `button#btnRetake`, `button#btnProceed`
- **Live Guidance Messages:** `.face-feedback-msg`, `.instruction-banner` (e.g., "Look straight", "Face well lit")

## 3. DOM Selectors & Locators
| Field / Action | Primary Selector | Alternative Selector | Description |
|---|---|---|---|
| Camera Viewport | `video#webcam` | `video.camera-preview` | Live WebRTC video feed container |
| Start Camera Button | `button:has-text("Start Camera")` | `#btnStartCamera` | Prompts browser for media permissions |
| Capture Snapshot Button | `button:has-text("Capture")` | `#btnCaptureSelfie` | Captures frame from live stream |
| Preview Canvas / Image | `canvas#previewCanvas` | `img.captured-preview` | Renders captured frame for user review |
| Submit Selfie Button | `button:has-text("Confirm & Continue")` | `#btnSubmitSelfie` | Submits validated photo to portal |
| Verification Error Alert | `.alert.alert-danger` | `#selfieErrorMsg` | Official validation rejection messages |

## 4. Execution Sequence (Compliant Human-in-the-Loop)
```mermaid
sequenceDiagram
    participant User
    participant Bot as Playwright Engine
    participant Portal as BLS Portal

    Bot->>Portal: Navigate to Selfie Verification Stage
    Bot->>Portal: Grant Browser Camera Permissions via context
    Bot->>Portal: Click "Start Camera"
    Portal-->>User: Active Webcam Video Stream Displayed
    Bot->>User: Display prompt / alert: "Please face the camera directly"
    Note over User,Portal: User performs compliant positioning and liveness actions
    User->>Bot: Approves frame or clicks "Capture"
    Bot->>Portal: Trigger Capture Snapshot
    Portal-->>Bot: Render Preview Image & Dimension/Lighting Check
    alt Image Validation Passes
        Bot->>User: Request Final Confirmation to submit selfie
        User-->>Bot: Confirmation Approved
        Bot->>Portal: Click "Confirm & Continue"
        Portal-->>Bot: Verification Accepted -> Proceed to Booking Summary
    else Image Validation Fails (e.g., poor lighting, face not centered)
        Portal-->>Bot: Display capture error notice
        Bot->>User: Notify error reason and prompt retake
        Bot->>Portal: Click "Retake"
    end
```

## 5. Technical Details & Quality Verification
- **Browser Context Media Permissions:** In Playwright, standard permissions are passed using `browser_context.grant_permissions(['camera'])`, enabling the genuine attached webcam device.
- **Pre-Flight Device Check:** Python script queries connected media devices to ensure a working camera is available before initiating the booking slot lock.
- **User Gate:** Final upload requires explicit user validation, ensuring no accidental or unreviewed images are submitted.
