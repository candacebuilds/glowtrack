# Embralen — Engineering and Product Decision Log

**Established:** December 1, 2026

Use this log to distinguish implemented decisions, accepted product directions and proposals. An accepted direction is not evidence that a feature exists. Record changes or superseding decisions rather than silently overwriting rationale.

## ADR-001 — Exclude generated wellness data from source control

**Status:** Implemented and verified — December 1, 2026  
**Evidence:** `609d3f9`; [project audit](PROJECT_AUDIT.md)

**Context:** The console prototype saved a journal to `glowtrack_data.json`, which was tracked and pushed in v0.5. The known historical entry was harmless development test data.

**Decision:** Add ignore rules, remove the journal from the Git index while retaining its local copy, and preserve the historical test-data commit rather than rewrite history.

**Alternatives:** Ignore rule alone (insufficient for an already tracked file); delete the local file (unnecessary data loss); rewrite history (not warranted for the confirmed test entry).

**Consequences:** The journal is excluded from current tracking. Prior Git objects retain test data. Plain-text storage and possible OneDrive sync remain; no comprehensive privacy claim is made. Use fictional data only in the legacy prototype.

**Verification:** Developer supplied `git ls-files`, `git check-ignore -v`, `Test-Path` and successful push output.

## ADR-002 — Preserve the project history and legacy prototypes

**Status:** Legacy relocation staged and tested; final privacy verification and commit pending — December 1, 2026  
**Evidence:** `6ea23de`, `b1b5e2c`, `bddb829`; [post-relocation results](testing/relocation-results-local.txt)

**Context:** GlowTrack evolved from a Python learning prototype into a planned successor with a broader purpose. The static web experiment was initially untracked.

**Decision:** Keep the existing repository and commits, preserve the web experiment separately, and retain the original implementation and learning documentation as historical evidence. Design the successor separately instead of silently replacing the prototype.

**Alternatives:** Start a new unrelated repository (loses continuous history); overhaul the old console implementation first (adds work not necessary for the proposed successor).

**Consequences:** The legacy prototype remains demonstrable with its documented limitations. The console and static web sources now reside under `legacy/python-console/` and `legacy/web-prototype/`. Git reported five 100% similarity renames, and the local characterization rerun matched all 17 baseline observations. Active paths are updated; historical audit paths remain unchanged. The repository name and root folder name remain unchanged. Final privacy verification and the relocation commit are pending.

## ADR-003 — Establish reproducible baseline checks

**Status:** Implemented and verified — December 1, 2026  
**Evidence:** `b1b5e2c`; [local results](testing/baseline-results-local.txt)

**Context:** Existing behavior must be known before the transition. Manual checks alone were difficult to reproduce consistently.

**Decision:** Retain a standard-library subprocess-based characterization harness and both recorded test runs. Use isolated working directories and fictional data.

**Consequences:** Seventeen observations were confirmed (7 functional passes, 10 reproduced limitations). This is not comprehensive coverage or a production-readiness assessment. Future application requirements need their own acceptance and regression tests.

## PD-001 — Essential care and support should remain accessible

**Status:** Accepted product direction; funding mechanism pending.

**Decision:** Keep essential care and support free of paywalls, avoid monetizing distress or selling wellness data, and evaluate voluntary contributions and other sustainable funding before operational commitments. Prefer feasible, maintainable features over expensive promises.

**Consequences:** Infrastructure, messaging costs, platform rules and maintenance need evaluation. No payment service or operational funding has been implemented.

## PD-002 — Connect users to support without operating a crisis service

**Status:** Accepted product direction; implementation pending.

**Decision:** Prioritize self-care, grounding, prerecorded audio, user-initiated trusted-contact texts and external crisis resources. Defer in-app live messaging, live voice, staffed crisis services and AI emotional-support chat. Embralen is not intended to diagnose, treat, monitor emergencies or guarantee assistance.

**Consequences:** Text and location workflows require consent, honest status feedback and failure handling. Automated SMS, widgets and platform integrations require feasibility decisions. Clinical content, accessibility, security and legal/privacy reviews remain necessary before release.

## PD-003 — Provisional product identity

**Status:** Accepted working name; public clearance pending.

**Decision:** Use Embralen as the successor's development name, with “Room to feel. Someone to turn to.” as a proposed tagline. Keep parent company naming separate. Preserve GlowTrack's original name in historical documentation.

**Consequences:** This is not a trademark clearance determination. Do not assume public naming is final or rename the repository in this milestone.

## ADR-004 — Successor technology and repository layout

**Status:** Proposed; not finalized.

**Context:** The developer is studying frontend and backend technologies. React and a Python backend, including Flask, are candidate choices. Data sensitivity and mobile support affect the architecture.

**Proposal:** The legacy archive has been established locally. Evaluate a separate frontend/backend structure within the existing repository. Finalize requirements, privacy boundaries, persistence and deployment tradeoffs before selecting frameworks or scaffolding the new application.

**Consequences:** No React, Flask, REST API, database, authentication or native mobile implementation is claimed. The proposed milestone order and directory layout may change after discovery.
