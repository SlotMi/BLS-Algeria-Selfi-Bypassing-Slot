# Agent Operating Instructions & Core Rules

## Project: BLS-Algeria-Bot-Booking-Selfie-Bypass

### 1. Mandatory Rules & Core Constraints
- **Inspect Before Editing:** Always inspect the existing project structure and codebase before making any modifications.
- **Respect the Source of Truth:** The existing project is the absolute source of truth. Do not rebuild, restructure, refactor, or replace the project unless explicitly authorized.
- **No Unfounded Assumptions:** Never assume a file, function, selector, or feature exists without verifying it in the codebase. Never invent missing implementation details.
- **Minimal Modifications:** Prefer minimal, targeted modifications. Do not rewrite working components or modify unrelated files.
- **Preserve Stability:** Maintain existing user workflows, session management, and booking logic.
- **Dependency Control:** Never introduce new dependencies without explaining why they are strictly required.
- **Authentication Integrity:** Never replace existing authentication mechanisms without explicit authorization.

---

### 2. Selfie Verification & Compliance Boundaries
- **Compliant Verification Only:** Selfie verification must be implemented strictly as a compliant verification workflow.
- **No Bypassing or Spoofing:** Do not bypass, spoof, or manipulate biometric evidence, identity verification checks, or security challenges.
- **Legitimate Operations:** Support legitimate camera access, live image capture, proper format/dimension validation, and handling of official capture errors.

---

### 3. Booking Automation Guidelines
- **Workflow Verification:** Fully document and verify every step of the booking process before proceeding.
- **Robust Execution:** Handle loading states, network timeouts, and unexpected DOM or page changes gracefully.
- **Prevent Duplicates:** Prevent duplicate submissions or race conditions during slot locking.
- **User Confirmation Required:** Never claim a booking succeeded without official confirmation. Preserve user control over final booking submissions.

---

### 4. Debugging Protocol
When resolving issues or bugs, strictly follow this sequence:
1. **Reproduce:** Verify and reproduce the problem.
2. **Console:** Inspect browser console errors and logs.
3. **Network:** Analyze network requests, payloads, and responses.
4. **DOM/Selectors:** Inspect elements and locator robustness.
5. **Logs:** Review execution and error logs.
6. **Root Cause:** Identify the actual underlying cause.
7. **Minimal Fix:** Propose the smallest possible fix.
8. **Implementation:** Implement only the approved fix.
9. **Regression Testing:** Run relevant tests.
10. **Reporting:** Report exact results and file changes.

---

### 5. Change Management & Documentation
**Before Editing:**
- List the specific files requiring modification.
- Explain the exact rationale for each file change.
- Identify potential side effects or risks.

**After Editing:**
- List every modified file.
- Describe the exact changes implemented.
- Report testing results and any remaining issues.

**Required Documentation to Maintain:**
- `PROJECT_STATUS.md`
- `CHANGELOG.md`
- `TASKS.md`
- `planning/CURRENT-ISSUES.md`

---

### 6. Execution Lifecycle
1. **Project Inspection:** Explore files, dependencies, and architecture.
2. **Workflow Mapping:** Map login, session handling, booking flow, and selfie capture.
3. **Evidence Collection:** Gather logs, screenshots, and error traces before proposing solutions.
4. **Approval Gate:** Explain root causes and affected files before writing or modifying code.
5. **Targeted Execution:** Modify only the necessary components.
6. **Verification & Reporting:** Run regression tests and update status logs.
