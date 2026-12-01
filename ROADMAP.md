# Embralen — Active Development Roadmap

**Updated:** December 1, 2026  
**Status:** Planning and transition; no new Embralen application implementation yet.  
**Name:** Provisional, pending legal clearance.

This roadmap replaces the active GlowTrack development plan. The [original roadmap](docs/history/GLOWTRACK_ROADMAP.md) is preserved unchanged as historical evidence; its unimplemented OOP redesign, future releases and ecosystem plans are not completed milestones.

## Completed baseline

- [x] GlowTrack Python v0.1–v0.5: console wellness features and single-entry JSON persistence.
- [x] Initial static HTML and Node.js exercise preserved in Git (`6ea23de`).
- [x] Journal excluded from current Git tracking (`609d3f9`); historical test data remains.
- [x] Application audit and reproducible characterization checks committed (`b1b5e2c`): 7 functional passes, 10 reproduced limitations, 0 not confirmed.

See [PROJECT_AUDIT.md](docs/PROJECT_AUDIT.md) for the baseline, limitations and evidence.

## M0 — Transition and discovery (in progress)

- [x] Modernize active documentation while preserving historical records (`bddb829`).
- [x] Relocate the legacy source files without rewriting Git history; all five renames reported 100% similarity.
- [x] Update legacy run and test instructions; rerun characterization checks after relocation (17 confirmed observations).
- [ ] Verify journal ignore rules after relocation and commit the transition.
- [ ] Finalize the product charter, requirements, user stories and acceptance criteria.
- [ ] Establish privacy, safety and accessibility requirements; map support and failure journeys.
- [ ] Create wireframes and design system; validate accessible interaction patterns.
- [ ] Record architecture, data storage and dependency decisions before scaffolding.

Exit criteria: preserved legacy source and baseline tests, approved initial requirements and architecture, clear boundaries between current implementation and planned functionality.

## M1 — Initial web experience (planned)

Build a small, accessible application shell and core self-care flows: mood check-in, affirmations, habits, hydration and journaling. Use fictional data during development and specify validation, persistence and deletion before accepting real sensitive records. Evaluate React as the frontend; framework choice is not final. No live data service is implied.

Exit criteria: agreed core flows work with validated test inputs, navigation and keyboard access are tested, and known failures are documented.

## M2 — Support and regulation toolkit (planned)

Develop persistent access to an “I Need Support” area, low-energy interaction options, gentle breathing, sensory grounding, prerecorded comfort audio, personal support planning and external crisis resources. Review content and emergency boundaries; provide useful offline options. Do not imply monitoring or guaranteed assistance.

Exit criteria: reviewed coping content, clear external-resource and emergency boundaries, accessible support journeys, tested offline/failure behavior where applicable.

## M3 — Persistence and backend foundation (planned)

Evaluate a Python backend (including Flask), REST API design and database options in alignment with coursework. Define data ownership, retention, authentication if required, access control, validation, export/delete, backups and protection in transit and at rest. Implement only after the relevant design decisions. Develop medication reminders and additional care history with non-prescriptive language; reminders do not provide medical advice.

Exit criteria: tested storage and API contracts, appropriate privacy controls for the data being collected, safe failure handling, and a documented development/demo environment. Real sensitive data remains out of public repositories and test fixtures.

## M4 — Trusted human connection (planned)

Build an opt-in support circle, user-approved text templates, device-based text initiation where supported, optional location sharing and practice mode. Consider consensually prerecorded familiar-voice audio. Keep external crisis resources accessible without relying on a support contact. Clearly distinguish text initiation from sending, delivery or acknowledgment. Evaluate automated SMS only after consent, reliability, cost and platform constraints are understood.

Exit criteria: explicit consent and cancellation, optional location, no misleading status claims, tested no-contact/no-network/no-response scenarios and privacy review.

## M5 — Mobile experience and operational readiness (planned)

Evaluate native/mobile architecture, notifications, offline support tools and an accessible support widget. Assess operating costs, maintenance responsibilities and funding options. No automatic dispatch or emergency response promises. Essential care and support remain free by design; do not fund them through distress-time payment prompts or wellness data sales.

Exit criteria: tested device capabilities and failure states, feasible operational plan, security/privacy/accessibility review and accurate limitations communicated to users.

## M6 — Public release evaluation (planned; no launch date)

Before any public release: obtain appropriate name clearance, content and safety review, privacy/legal and security review, accessibility testing, reliability checks, operational funding and a carefully scoped beta plan. Public release depends on readiness, not completion of coursework or a calendar deadline.

## Deferred / outside current scope

In-app live messaging and voice calls, staffed crisis services and AI emotional-support chat are not active development commitments. Other wellness ecosystem products are separate projects. Automated SMS and native widgets require their own feasibility decisions; they are not promised capabilities.

## Working practices

For each milestone: define requirements and acceptance criteria, build a small increment, test, document actual results and limitations, then commit. Update the README only as implementation becomes verified. Preserve the distinction between implemented, experimental, planned and deferred work. Technical choices, milestone order and scope may change as evidence warrants; record significant changes in the [decision log](docs/DECISION_LOG.md).
