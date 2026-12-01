# GlowTrack → Embralen: Project Audit

**Date:** December 1, 2026  
**Document version:** 1.1 — locally verified baseline  
**Author:** Candace (developer; audit prepared with AI assistance)  
**Baseline:** GlowTrack Python v0.5 — Memory, Milestone 1  
**Repository:** `candacebuilds/glowtrack`  
**Latest evidenced commit:** `6ea23de`  
**Successor:** Embralen (provisional name, pending legal clearance)

## 1. Purpose and scope

Establish the original project's implementation and known limitations before transitioning to Embralen. Preserve the original source and Git history. Distinguish implemented, experimental, planned and deferred work. The audit is not a security certification, clinical review or public release approval.

### Evidence and method

- Python source supplied by the developer in chat and reported as the latest version; copied into an isolated environment for runtime checks. The copy has not been compared byte-for-byte against the Git object at HEAD.
- Uploaded `index.html`, `hello-node.js`, `README.md`, `ROADMAP.md` and `development_log.md`; CSS and application JavaScript reported empty by the developer, with the stylesheet also shown empty in VS Code.
- Developer-provided Git terminal output, including commit identifiers, tracked files, privacy change and successful pushes. No independent remote inspection performed.
- Runtime characterization script `tests/legacy/verify_glowtrack.py` (now placed in the local repository according to the successful execution command), executed on Python 3.13.5 in temporary directories with fictional data. The developer reran the same script against the local `self_care_tracker` in Windows PowerShell and reported all 17 scenarios confirmed (7 functional passes, 10 reproduced limitations, 0 not confirmed). The exact interpreter version for that rerun was not printed; earlier terminal evidence shows a Python 3.14 installation. See `docs/testing/baseline-results-local.txt` for the supplied output. Node.js exercise executed on Node 22.16.0.

## 2. Repository baseline

The original branch was `main`, with nine commits before this audit. Two additional commits have been confirmed through supplied terminal output, bringing the evidenced main-branch history to eleven commits. The last push advanced `main` from `609d3f9` to `6ea23de`. The developer’s subsequent `git status` confirms `main` is up to date with the local remote-tracking reference `origin/main`, with only the new audit and testing directories untracked.

| Commit | Recorded change |
|---|---|
| `ca126db` | Initial GlowTrack console app |
| `9e9a584` | Updated project README |
| `f4a8d62` | Added mood tracking, affirmations, and habit tracker |
| `8500c76` | Updated development log |
| `4c53aaa` | Refactored app into reusable functions |
| `d7c36dd` | Added repeating menu with while loop |
| `786ec2f` | Version 0.3: Added repeating menu system |
| `71d1fb9` | Version 0.4: Added water intake tracker |
| `e8efd57` | Version 0.5: Add journal persistence with JSON |
| `609d3f9` | Protect local wellness data and establish gitignore rules |
| `6ea23de` | Preserve initial GlowTrack web prototype |

### Verified tracked tree at the latest evidenced commit

```text
glowtrack/
├── .gitignore
├── README.md
├── ROADMAP.md
├── development_log.md
├── self_care_tracker
└── web-app/
    ├── hello-node.js
    ├── index.html
    ├── script.js
    └── style.css
```

The local `glowtrack_data.json` is intentionally ignored, not part of the current tracked tree. The developer verified its continued local existence after untracking and after the automated test run with `Test-Path` returning `True`; `git check-ignore -v` confirms the applicable rule at `.gitignore:2`. The screenshot also showed an apparently empty `Python Console/` folder; Git does not track empty directories. The source filename has no `.py` extension at this baseline.

## 3. Implemented Python functionality

| Function | Verified behavior | Limitation |
|---|---|---|
| `main()` | Repeating menu, invalid menu feedback, exit | Direct call on import; tightly coupled to terminal |
| `log_mood()` | Four recognized mood responses | Case-sensitive; no history |
| `track_habits()` | Counts four predefined habits | No customization, validation or persistence |
| `show_affirmation()` | Selects from five messages using `random.choice()` | Random selection can repeat |
| `track_water()` | Calculates intake and remaining amount against 64 oz | Resets each call; accepts negatives; nonnumeric input crashes |
| `journal_entry()` | Writes a dictionary to JSON using `json.dump()` | Overwrites prior entry; accepts empty input |
| `view_journal()` | Reads saved entry using `json.load()` | Missing, malformed or unexpected data can crash |

Architecture: procedural, single Python source file; seven functions; standard library `random` and `json`; console input/output; local plain-text JSON for the latest journal entry only. Mood, habit and hydration history are not persisted. No OOP redesign, API, database, authentication or clinical support system has been implemented in the supplied source.

## 4. Web experiment

`index.html` includes HTML5 structure, language declaration, UTF-8, viewport metadata, a title, heading, introductory paragraph, check-in heading, and four native mood buttons in a named container. There is no stylesheet or script reference. The CSS and application JavaScript files are reported empty. Mood buttons have no implemented wellness behavior. `hello-node.js` prints a greeting and successfully ran in the audit environment; it is an environment exercise, not a server or backend.

**Status:** experimental static interface, preserved at `6ea23de`. No Embralen web implementation or React application exists in the evidence reviewed.

## 5. Reproducible characterization checks

The audit script launches the supplied Python program as a subprocess and uses temporary working directories so it does not overwrite the developer's journal. The checks characterize existing behavior, not production requirements.

| ID | Scenario | Observed result |
|---|---|---|
| T01 | Invalid menu option and exit | Pass: menu repeats and exits normally |
| T02 | Four recognized moods | Pass: expected responses displayed |
| T03 | Affirmation | Pass: output belongs to predefined list |
| T04 | Two completed habits of four | Pass: 2/4 |
| T05 | Hydration inputs 24, 40, 64, 80 | Pass: remaining values 40, 24, 0, 0 |
| T06 | Journal viewing before a file exists | Reproduced: `FileNotFoundError` |
| T07 | Save fictional journal | Pass: JSON created with expected entry |
| T08 | Retrieve journal in new process | Pass: persisted entry displayed |
| T09 | Save second entry | Reproduced: first entry overwritten |
| T10 | Empty entry | Reproduced: empty string saved |
| T11 | Malformed JSON | Reproduced: `JSONDecodeError` |
| T12 | JSON missing journal key | Reproduced: `KeyError` |
| T13 | Nonnumeric hydration input | Reproduced: `ValueError` |
| T14 | Negative hydration input | Reproduced: negative total accepted |
| T15 | Add water twice | Reproduced: total resets |
| T16 | Uppercase mood | Reproduced: tailored response skipped |
| T17 | Unexpected habit response | Reproduced: treated as incomplete |

**Result:** Both the isolated audit run and the developer’s local rerun reported 17 scenarios: 7 functional passes, 10 reproduced limitations, 0 unconfirmed observations. The local rerun output is preserved separately in `docs/testing/baseline-results-local.txt`. A reproduced limitation is not a successful acceptance test. Earlier terminal evidence from the developer also confirms journal retrieval, invalid menu handling and exit. These checks are not comprehensive coverage or evidence of production reliability.

To rerun from the existing repository root after placing the script at the proposed location:

```powershell
python tests/legacy/verify_glowtrack.py ./self_care_tracker
```

## 6. Technical debt register

| ID | Finding | Priority | Proposed treatment |
|---|---|---|---|
| TD-001 | Unhandled journal read errors | High | Validate storage and handle failures in successor |
| TD-002 | Plain-text journal storage | High | Design privacy-conscious storage; use fictional legacy data |
| TD-003 | Latest-entry overwrite | High | Implement dated records and safe persistence |
| TD-004 | Hydration resets each call | Medium | Separate and persist daily state |
| TD-005 | Weak input validation | Medium | Validate input and provide helpful feedback |
| TD-006 | No dated wellness records | Medium | Design record models and history |
| TD-007 | Logic coupled to terminal I/O | Medium | Separate UI, domain logic and persistence |
| TD-008 | Hardcoded routines and goal | Low | Allow appropriate user preferences |
| TD-009 | No dedicated storage module | Medium | Design a persistence boundary |
| TD-010 | No preexisting automated suite evidenced | Medium | Establish regression tests; audit script is initial evidence |
| TD-011 | `main()` runs on import | Low | Avoid import side effects in successor |

Priorities reflect the proposed successor, not an assertion that the legacy prototype is a production service.

## 7. Privacy finding and remediation

**PRV-001: User-generated journal data in source control.** Introduced in `e8efd57`; the developer inspected the committed contents and established that the known entry was harmless development test data. The file was removed from the Git index using `git rm --cached`, an ignore rule was created and verified, and commit `609d3f9` was pushed. The subsequent tracked-file listing excludes the journal file. The preventative Git control is implemented and verified locally: the journal remains excluded from `git ls-files`, `Test-Path` returns `True`, and `git check-ignore -v` identifies `.gitignore:2:glowtrack_data.json`.

**Decision:** retain historical commits because the known historical entry is test data. Do not rewrite history unnecessarily. An ignore rule does not encrypt data, eliminate old Git objects, remove existing copies, or prevent syncing through OneDrive. Avoid real wellness data in this legacy prototype. No claim of comprehensive privacy protection is made.

## 8. Documentation review

| File | Findings and next action |
|---|---|
| `README.md` | Preserve purpose and release history; add explicit habit/journal features, running instructions, accurate random and hydration behavior, known limitations, privacy notice and status distinctions. |
| `ROADMAP.md` | Preserve historical versions and unimplemented plans; supersede the OOP console redesign and old ecosystem naming with a separately labeled active Embralen roadmap. |
| `development_log.md` | Preserve original dated entries and personal learning voice; fix duplicate main heading and hierarchy; append clearly dated retrospective entries for the web experiment and transition audit. |

The uploaded documents remain unchanged at this audit stage.

## 9. Transition scope and proposed next steps

Embralen is the planned successor, a complete mental wellness companion balancing everyday self-care and in-the-moment support. Product discovery is underway. Core care and support are intended to remain free; external crisis resources, prerecorded grounding, trusted-contact texts and optional location sharing are planned. In-app live chat, live voice calls and staffed crisis services are deferred. No such features are represented as implemented. Public launch is contingent on safety, clinical content, privacy, security, accessibility and reliability review, funding and name clearance.

Proposed strategy: retain the same Git history, archive the Python and static web prototypes in a clearly marked legacy area, and create a separate successor application. React and a Python backend remain proposals until architecture decisions are recorded. Use a fresh version sequence for Embralen without rewriting GlowTrack history.

Next: commit this audit with its characterization script and both test records (local Git status, test results and journal exclusion have been verified), revise project documentation, approve the transition structure, finalize requirements and architecture, then develop in small testable milestones. Do not claim new implementation before it exists.

## 10. Portfolio evidence boundary

Demonstrable work: a Python console wellness prototype, function refactoring, menu navigation, basic JSON persistence, an experimental HTML page, iterative Git history, and a committed Git data-exclusion improvement. The audit identifies technical limitations and includes reproducible characterization checks, with matching results from the isolated and developer-local runs. The new product vision is planning work; it is not a released or production-ready application.

**Rule:** Showcase what has been built, not what is intended to be built.
