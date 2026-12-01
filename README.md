# Embralen (formerly GlowTrack)

*Room to feel. Someone to turn to.*

An independent software engineering project evolving from a Python self-care prototype into a mental wellness companion for everyday care and in-the-moment emotional support.

**Project status (December 1, 2026):** Product discovery and transition. Embralen is a provisional development name pending legal clearance. The working implementation is GlowTrack v0.5, a console-based learning prototype. The new Embralen application has not been implemented and is not available as a public wellness service.

## Purpose

The goal is to make self-care and reaching out for support easier through compassionate, accessible technology. Essential care and support are intended to remain free. Embralen is not intended to diagnose, treat, monitor emergencies or replace professional care.

## Current implementation — GlowTrack v0.5

| Feature | Current behavior |
| --- | --- |
| Mood check-in | Collects input and displays tailored responses for happy, sad, stressed and tired. |
| Habit tracker | Counts completion of four predefined habits per check. |
| Affirmations | Randomly selects from five messages; selections can repeat. |
| Hydration | Calculates progress toward a fixed 64 oz demonstration goal for one invocation. |
| Journal | Saves the latest entry to local JSON and retrieves it in subsequent sessions. |
| Navigation | Repeating console menu with invalid-option feedback and an exit option. |

The experimental `legacy/web-prototype/` contains a static HTML mood check-in interface, empty CSS and application JavaScript files, and a Node.js greeting exercise. It has no implemented mood-button behavior, backend or connection to the Python prototype.

## Run the legacy prototype

Requirements: Python 3 installed; no third-party Python dependencies. Git is optional for cloning.

```powershell
git clone https://github.com/candacebuilds/glowtrack.git
cd glowtrack
python ./legacy/python-console/self_care_tracker.py
```

If you already have the repository, run the last command from its root. Select a numbered menu option. To try journal retrieval, first save a fictional entry using option 5. To preview the static web experiment, open `legacy/web-prototype/index.html` in a browser. The optional environment exercise runs with `node legacy/web-prototype/hello-node.js` if Node.js is installed.

**Use fictional data only.** This prototype is not intended for real wellness records. Journal data is plain-text JSON in the current working directory, and saving an entry replaces the previous entry. The default hydration goal is a programming example, not medical advice.

## Testing and known limitations

From the repository root:

```powershell
python tests/legacy/verify_glowtrack.py ./legacy/python-console/self_care_tracker.py
```

The script uses temporary working directories and fictional inputs. Both the isolated audit and the developer's local Windows run confirmed 17 characterization scenarios: **7 functional passes, 10 reproduced limitations, 0 unconfirmed observations**. Reproduced limitations are not acceptance-test passes or evidence of production readiness.

After relocating the five legacy files, Git reported 100% content similarity for each rename and the developer reran all 17 checks with identical results. See the [post-relocation results](docs/testing/relocation-results-local.txt). The audit records the original paths as a historical snapshot.

Known limitations include missing or invalid journal data causing errors, single-entry overwrite, empty journal acceptance, nonnumeric or negative hydration input, hydration state resetting between calls, limited input validation and no persistent mood, habit or hydration history. See the [project audit](docs/PROJECT_AUDIT.md) for the full register and [local test results](docs/testing/baseline-results-local.txt) for the recorded observations.

## Privacy improvement

Commit `609d3f9` removed the generated journal file from Git tracking and introduced ignore rules. The local file remained available and the ignore rule was verified. The historical committed entry was development test data and remains in Git history. `.gitignore` is not encryption and does not prevent external backup or cloud synchronization. Do not commit journal data, secrets or credentials.

## Technologies used in this project

- Python: functions, loops, conditionals, lists, dictionaries, standard-library `random` and `json`, file I/O and numeric calculations.
- HTML: initial document structure and mood buttons; JavaScript/Node.js: environment greeting exercise only.
- Git, GitHub, VS Code and Markdown: version control and documentation.
- Python standard-library characterization script: subprocess-based verification of legacy behavior.

React, Flask, REST APIs, SQL and authentication are not implemented in the current project. They will be evaluated during architecture planning.

## Development history

| Milestone | Implemented work |
| --- | --- |
| GlowTrack v0.1 | Initial console application |
| v0.2 | Mood, habits, affirmations and function refactoring |
| v0.3 | Repeating menu and application flow |
| v0.4 | Hydration calculations and progress feedback |
| v0.5 | Latest-entry JSON saving and retrieval |
| December 1, 2026 | Privacy remediation (`609d3f9`), web prototype preservation (`6ea23de`), audit and reproducible tests (`b1b5e2c`), documentation modernization (`bddb829`), and verified legacy relocation |

## Planned successor — Embralen

The proposed direction includes emotional check-ins, private journaling, self-care routines, medication reminders, guided breathing and grounding, a personal support plan, trusted-contact texts with optional location, and links to external crisis resources. Offline coping tools, prerecorded audio and a future mobile support widget are also proposed. Live in-app chat, live voice calls and staffed crisis services are outside the current scope. No support alerts, clinical services or emergency monitoring currently operate.

All planned features are subject to requirements, feasibility, safety, privacy, accessibility and testing reviews. See the [active roadmap](ROADMAP.md) for development milestones.

## Project documentation

- [Development log](development_log.md) — learning history and engineering milestones.
- [Historical GlowTrack roadmap](docs/history/GLOWTRACK_ROADMAP.md) — original plans preserved as historical evidence.
- [Project audit](docs/PROJECT_AUDIT.md) — verified baseline and technical debt.
- [Decision log](docs/DECISION_LOG.md) — rationale and status of important decisions.
- [Isolated test results](docs/testing/baseline-results.txt) and [local test results](docs/testing/baseline-results-local.txt).

## Author

Created by Candace as an independent software engineering and portfolio project. The project grows alongside my education, with a focus on practical problem-solving, responsible design and transparent development. Documentation and the baseline test harness were prepared with AI assistance; local execution and repository changes were performed and verified by the developer.

**Portfolio principle:** Showcase what has been built, not what is intended to be built.
