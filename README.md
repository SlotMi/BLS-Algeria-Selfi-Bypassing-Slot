<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B0E14,50:0F2744,100:1a3a6b&height=200&section=header&text=BLS%20Algeria%20AutoBot&fontSize=42&fontColor=6AA9FF&animation=fadeIn&fontAlignY=38&desc=Automated%20Appointment%20Booking%20Engine&descAlignY=58&descSize=18&descColor=A0C4FF"/>

<br/>

<img src="https://readme-typing-svg.demolab.com/?font=JetBrains+Mono&size=20&pause=1000&color=6AA9FF&center=true&vCenter=true&width=720&lines=BLS+Algeria+%E2%80%94+Visa+Appointment+AutoBot;Algiers+%7C+Oran+%7C+Constantine+Centers;Real-Time+Telegram+%26+WhatsApp+Alerts;Compliant+Selfie+Verification+Engine;Python+%2B+Playwright+Automation+Core" alt="Typing SVG"/>

<br/><br/>

<img src="https://img.shields.io/badge/STATUS-ACTIVE-7FD8B5?style=for-the-badge&labelColor=0F2744"/>
<img src="https://img.shields.io/badge/TARGET-BLS%20ALGERIA-3F7FE0?style=for-the-badge&labelColor=0F2744"/>
<img src="https://img.shields.io/badge/PLATFORM-WINDOWS-0078D6?style=for-the-badge&logo=windows&logoColor=white&labelColor=0F2744"/>
<img src="https://img.shields.io/badge/BUILT%20WITH-PYTHON%20%2B%20PLAYWRIGHT-6AA9FF?style=for-the-badge&logo=python&logoColor=white&labelColor=0F2744"/>

<br/><br/>

<img src="https://img.shields.io/badge/RUNTIME-Python%203.10+-3776AB?style=for-the-badge&logo=python&logoColor=white&labelColor=0F2744"/>
<img src="https://img.shields.io/badge/AUTOMATION-Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white&labelColor=0F2744"/>
<img src="https://img.shields.io/badge/ALERTS-Telegram%20%26%20WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white&labelColor=0F2744"/>
<img src="https://img.shields.io/badge/LICENSE-Private-FF6B6B?style=for-the-badge&labelColor=0F2744"/>

</div>

---

<div align="center">

## 🧭 What is BLS Algeria AutoBot?

</div>

**BLS Algeria AutoBot** is a precision-engineered appointment automation system designed to monitor the official **BLS Spain Algeria** visa appointment portal around the clock — detecting newly released slots the moment they appear and securing bookings automatically.

It handles the full lifecycle from authentication, center & visa category selection, real-time slot polling, compliant selfie identity verification (via live webcam), through to final booking confirmation — all with **human-in-the-loop approval gates** at every critical step.

> 📡 The instant an appointment slot opens, you receive a real-time alert on **Telegram and WhatsApp** — no more manual refreshing, no more missed windows.

---

<br/>

## ⚡ Core Features

<div align="center">

| | Feature | Description |
|:---:|---|---|
| 🟢 | **Auto Booking Engine** | Monitors BLS Algeria portal 24/7 and locks open slots within seconds of release. |
| 🏙️ | **Multi-Center Support** | Full support for all VAC locations — **Algiers, Oran, Constantine**, and more. |
| 🗂️ | **All Visa Categories** | Tourist, Business, Family Reunification, Study, and all other BLS Algeria visa types. |
| 🔐 | **Session Persistence** | Encrypted browser session caching — avoids redundant logins and re-authentication. |
| 🤳 | **Compliant Selfie Flow** | Real webcam integration with **live human approval gate** before every capture submission. |
| 🔁 | **Resilient Slot Polling** | Jittered interval polling with exponential backoff — zero portal flooding or IP bans. |
| 🔔 | **Real-Time Notifications** | Instant Telegram & WhatsApp alerts on slot detection, booking confirmation, or errors. |
| 🧱 | **State Machine Core** | Deterministic booking lifecycle with illegal transition prevention and error recovery. |
| 📸 | **Audit Trail & Receipts** | Auto-screenshots of every confirmation page with structured log entries in `reports/`. |
| ⚙️ | **Zero-Hardcode Config** | All credentials, centers, and preferences live in a local `.env` — never in code. |

</div>

<br/>

---

## 🗺️ How It Works

```mermaid
flowchart LR
    A([🚀 Launch Bot]) --> B[Load Config & Session]
    B --> C{Session Valid?}
    C -->|Yes| E
    C -->|No| D[Login + OTP Entry]
    D --> E[Select Center & Category]
    E --> F[🔄 Slot Polling Loop]
    F -->|No slot| F
    F -->|Slot found!| G[Lock Slot]
    G --> H[🤳 Selfie Verification]
    H --> I{User Approves?}
    I -->|No / Retake| H
    I -->|Yes| J[Submit to Portal]
    J --> K{Confirmed?}
    K -->|Yes| L([✅ Booking Complete])
    K -->|Error| M[Retry / Backoff]
    M --> F
    L --> N((📨 Telegram Alert))
    L --> O((📱 WhatsApp Alert))
    L --> P[(📄 Receipt Saved)]
```

<br/>

```mermaid
stateDiagram-v2
    [*] --> UNAUTHENTICATED
    UNAUTHENTICATED --> AUTHENTICATED : Login + OTP verified
    AUTHENTICATED --> CENTER_SELECTED : Center & category set
    CENTER_SELECTED --> MONITORING_SLOTS : Polling started
    MONITORING_SLOTS --> SLOT_LOCKED : Open slot detected
    SLOT_LOCKED --> AWAITING_VERIFICATION : Selfie stage entered
    AWAITING_VERIFICATION --> PENDING_CONFIRMATION : Selfie approved & submitted
    AWAITING_VERIFICATION --> SLOT_LOCKED : Retake requested
    PENDING_CONFIRMATION --> COMPLETED : User confirms & booking sent
    COMPLETED --> [*]
    MONITORING_SLOTS --> ABORTED : User cancels
    PENDING_CONFIRMATION --> ABORTED : User cancels at review
```

<br/>

---

## 🏗️ Project Architecture

```
BLS-Algeria-AutoBot/
│
├── 📄 AGENTS.md                    ← Agent rules, compliance & debugging protocol
├── 📄 README.md                    ← This file
├── 📄 PROJECT_STATUS.md            ← Live development status & health metrics
├── 📄 CHANGELOG.md                 ← Full version history
├── 📄 TASKS.md                     ← Phased roadmap & task tracking
├── 📄 requirements.txt             ← Python dependency manifest
│
├── 📁 src/                         ← Core automation engine
│   ├── main.py                     ← Entry point — wires all services
│   ├── config/
│   │   └── settings.py             ← Pydantic-validated .env loader
│   ├── core/
│   │   ├── browser.py              ← Playwright context factory + session + camera
│   │   └── state_machine.py        ← BookingState enum + transition guard
│   └── services/
│       ├── auth_service.py         ← Login, session check, OTP (user-entered only)
│       ├── booking_service.py      ← Slot polling (jitter) + race-condition guard
│       ├── verification_service.py ← Real webcam capture, human approval gate
│       └── audit_service.py        ← Confirmation extraction + receipt screenshot
│
├── 📁 workflows/                   ← Step-by-step portal interaction maps
├── 📁 architecture/                ← System diagrams and blueprints
├── 📁 config/                      ← Environment templates
├── 📁 planning/                    ← Issue registry and roadmaps
├── 📁 testing/                     ← Test suites
├── 📁 logs/                        ← Runtime logs (git-ignored)
└── 📁 reports/                     ← Booking receipts & screenshots (git-ignored)
```

<br/>

---

## 🖥️ Tech Stack

<div align="center">

<img src="https://img.shields.io/badge/Python%203.10+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white"/>
<img src="https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white"/>
<img src="https://img.shields.io/badge/python--dotenv-ECD53F?style=for-the-badge&logo=dotenv&logoColor=black"/>
<img src="https://img.shields.io/badge/Chromium-4285F4?style=for-the-badge&logo=googlechrome&logoColor=white"/>
<img src="https://img.shields.io/badge/Telegram%20Bot%20API-2AABEE?style=for-the-badge&logo=telegram&logoColor=white"/>
<img src="https://img.shields.io/badge/WhatsApp%20Alerts-25D366?style=for-the-badge&logo=whatsapp&logoColor=white"/>
<img src="https://img.shields.io/badge/Windows%2010%2F11-0078D6?style=for-the-badge&logo=windows&logoColor=white"/>

</div>

<br/>

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10 or later
- Windows 10 / 11
- A working webcam (required for selfie verification step)
- A BLS Algeria applicant account

### 2. Installation

```bash
# Clone or download the project
cd "BLS-Algeria-AutoBot"

# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browser engine
playwright install chromium
```

### 3. Configuration

```bash
# Copy the environment template
copy config\.env.example .env
```

Open `.env` and fill in your details:

```env
BLS_EMAIL=your_email@example.com
BLS_PASSWORD=your_password

CENTER=Oran           # Algiers | Oran | Constantine
CATEGORY=Normal
VISA_TYPE=Tourist

POLL_INTERVAL_MIN=25
POLL_INTERVAL_MAX=55
```

### 4. Run

```bash
python -m src.main
```

> The bot will open a visible browser window, authenticate, and begin monitoring. You will be prompted in the terminal at every critical decision point (OTP, selfie review, final booking confirmation).

<br/>

---

## 🔔 Notification Setup

<details>
<summary><b>📨 Telegram Alerts — Setup Guide</b></summary>
<br/>

1. Open Telegram → message **[@BotFather](https://t.me/BotFather)** → `/newbot` → copy the **Bot Token**.
2. Message your bot once to initialize the chat.
3. Get your **Chat ID** via [@userinfobot](https://t.me/userinfobot).
4. Add to your `.env`:
   ```env
   TELEGRAM_BOT_TOKEN=your_token_here
   TELEGRAM_CHAT_ID=your_chat_id_here
   ```

</details>

<details>
<summary><b>📱 WhatsApp Alerts — Setup Guide</b></summary>
<br/>

WhatsApp alerts are delivered via a notification gateway integration.  
Contact via the links below to receive your API credentials and setup instructions.

</details>

<br/>

---

## 🛡️ Safety & Compliance

> [!IMPORTANT]
> This bot is built on a strict **human-in-the-loop** design. It does **not** bypass, spoof, or manipulate any biometric challenge, identity verification, CAPTCHA, or security gate.

| Principle | Implementation |
|---|---|
| **No Biometric Spoofing** | Real webcam via browser `getUserMedia` — no virtual cameras or injected media |
| **User OTP Entry** | OTP is always entered by the human via terminal prompt — never intercepted |
| **User Approval Gate** | Selfie capture requires explicit user confirmation before submission |
| **Final Submit Gate** | Booking is never submitted without user typing `CONFIRM` in the terminal |
| **No Credential Storage** | Credentials live only in a local untracked `.env` file — never in source code |
| **Rate Limiting** | Jittered polling intervals (25–55s) — no portal flooding |

<br/>

---

## ⚠️ Disclaimer

This tool automates interactions with the official BLS Spain Algeria visa appointment portal to assist legitimate visa applicants. You are solely responsible for using it in compliance with BLS Spain's Terms of Service and applicable Algerian and Spanish regulations. The developer assumes no liability for accounts suspended, appointments lost, or any consequences arising from misuse.

<br/>

---

## 📬 Contact & Support

<div align="center">

**Have questions, need a custom setup, or want to report an issue?**

<br/>

<a href="https://wa.me/201200655872" target="_blank">
  <img src="https://img.shields.io/badge/WhatsApp-Chat%20Now-25D366?style=for-the-badge&logo=whatsapp&logoColor=white&labelColor=075E54"/>
</a>
&nbsp;&nbsp;
<a href="https://t.me/SlotsScraps" target="_blank">
  <img src="https://img.shields.io/badge/Telegram-@SlotsScraps-2AABEE?style=for-the-badge&logo=telegram&logoColor=white&labelColor=1A1F36"/>
</a>

<br/><br/>

<sub>Response time: typically within a few hours · Arabic & English supported</sub>

</div>

<br/>

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1a3a6b,50:0F2744,100:0B0E14&height=130&section=footer"/>

<sub>Built with ⚙️ automation, ☕ patience, and a lot of retries.</sub>

<br/>

<img src="https://img.shields.io/badge/Made%20for-BLS%20Algeria%20Applicants-6AA9FF?style=flat-square&labelColor=0F2744"/>

</div>
