# GlowTrack → Embralen Development Log

Original GlowTrack entries are retained below with heading formatting normalized. Later entries are labeled by date; earlier plans remain historical, not completed work.

## May 30, 2026

### Features Added
- Mood tracking system
- Personalized mood responses
- Random affirmation generator
- Habit tracker
- Habit completion counter

### Challenges Encountered
- Multiple indentation errors
- Variable scope issue with `answer`
- Learning how loop indentation affects program flow
- Forgot to save README before committing 😭

### What I Learned
- How `for` loops process lists
- How counters work using `+= 1`
- How program flow changes based on indentation
- How to use `random.choice()` with lists
- The importance of saving files before committing to Git

### Next Planned Features
- Refactor code into functions
- Water intake tracking
- Journaling section
- Data saving with CSV or JSON

## May 31, 2026

### Refactoring Improvements

- Created log_mood() function
- Created track_habits() function
- Created show_affirmation() function
- Simplified main() into a menu controller

### What I Learned

- Functions help organize large programs
- Each function should have a single responsibility
- Refactoring improves readability without changing functionality
- Clean code is easier to maintain and expand

## Version 0.3

### Feature Added
- Implemented a repeating main menu using a `while` loop.
- The application now stays open after completing an action and only exits when the user selects "Exit."

### Why This Matters
Previously, GlowTrack closed after completing a single task. The new menu system creates a smoother user experience and makes the application behave more like a real program.

### Challenges
- Learned how to use a `while True` loop.
- Used the `break` statement to exit the program cleanly.
- Tested each menu option to ensure it returned to the main menu correctly.

### What I Learned
- How `while` loops can keep a program running.
- When to use `break` to stop a loop.
- How to improve the overall user experience with better program flow.

### Next Goals
- Add a water intake tracker.
- Add a journaling feature.
- Begin saving user data to JSON files.

## July 12, 2026 — Version 0.4 – Water Tracker

### Feature Added
- Added a daily water intake tracker.
- Set a default daily hydration goal of 64 ounces.
- Allowed users to enter the number of ounces consumed.
- Calculated the current total and remaining ounces.
- Added progress-based encouragement messages.
- Prevented remaining ounces from displaying as a negative number after the goal is reached.

### Challenges
- Converting user input from text into an integer.
- Deciding where the progress conditions should be placed.
- Handling totals that exceeded the daily goal.
- Removing duplicated menu code that affected program flow.

### What I Learned
- How to convert user input using `int()`.
- How to update a numeric total with `+=`.
- How to calculate remaining progress using subtraction.
- How to use `if`, `elif`, and `else` with numeric values.
- How to adjust calculated values to improve the user experience.
- How to debug duplicated code and indentation problems.

### Next Goals
- Add a journaling feature.
- Add better input validation.
- Save wellness data using JSON.

## July 30, 2026 — Version 0.5 – Memory (Milestone 1)

### Feature Added
- Journal Entry feature
- JSON integration
- Ability to save journal entries
- Ability to load saved journal entries

### Learned
- Importing Python's JSON module
- Creating dictionaries for structured data
- Writing JSON files with json.dump()
- Reading JSON files with json.load()
- Difference between read ("r") and write ("w") file modes

### Next Goals
- Handle missing save files gracefully
- Save multiple journal entries
- Expand JSON to store moods, water intake, and habits

---

## December 1, 2026 — Retrospective: initial web experiment and expanded product vision

### Earlier work reviewed
- Created an initial HTML page with a heading, introductory text and four mood buttons. The CSS and application JavaScript files were still empty; no wellness interaction was connected.
- Created a small Node.js greeting exercise to explore the development environment, not a backend service.
- Expanded the product vision beyond daily self-care toward a complete mental wellness companion with accessible support tools. Embralen is the provisional successor name; legal clearance is pending.

### Product direction
- Keep essential care and support accessible without a paywall.
- Prioritize practical self-care, grounding, trusted-contact texts and external crisis resources. Defer live in-app chat, voice and staffed services.
- Preserve GlowTrack's development history. The new application is still in discovery.

## December 1, 2026 — Application audit and privacy remediation

### Work completed
- Reviewed the Python source, static web experiment, original documentation, Git history and tracked files.
- Identified that the generated journal file was committed in v0.5. Inspected the historical entry and confirmed the known committed content was harmless development test data.
- Created `.gitignore`, removed the journal from the Git index without deleting its local copy, verified the ignore rule and pushed commit `609d3f9`.
- Preserved the initial web experiment in a separate commit, `6ea23de`.

### Verification and lessons
- `git rm --cached` separates Git tracking from the local file. An ignore rule alone does not untrack existing files or remove past commits.
- Verified the journal remained locally available and excluded from the tracked file list.
- Local plain-text storage and external synchronization remain risks; use fictional data in the legacy prototype.
- Selective staging helps keep unrelated changes and generated private data out of commits.

## December 1, 2026 — Reproducible characterization checks

### Work completed
- Ran the supplied Python standard-library characterization harness against the local console application using temporary directories and fictional data.
- The local run matched the isolated audit: 17 confirmed scenarios, including 7 functional passes and 10 reproduced limitations, with 0 unconfirmed observations.
- Recorded the audit, harness and both result files in commit `b1b5e2c`, pushed to GitHub and confirmed a clean working tree.

### Engineering lessons
- Characterization checks document how existing software behaves before redesign. A reproduced bug is evidence, not a production acceptance-test pass.
- The audit exposed missing error handling, weak input validation, overwriting journal entries and resetting hydration totals.
- Commit history and reproducible output provide stronger portfolio evidence than a list of intended features.

### Next goals (planned)
- Modernize active project documentation and preserve the original roadmap.
- Establish the legacy folder structure, then finalize requirements, user journeys, safety/privacy constraints and architecture for Embralen.
- Build, test and document verified functionality in small increments. No new Embralen web implementation has started.

The audit and test harness were prepared with AI assistance; the developer executed local checks and committed the verified work.


## December 1, 2026 — Documentation modernization and legacy relocation

### Work completed
- Modernized the active README and roadmap, retained the original GlowTrack roadmap, and established a decision log in commit `bddb829`. The commit was pushed and the working tree was confirmed clean before relocation.
- Used `git mv` to move the console source to `legacy/python-console/self_care_tracker.py` and the four original web files to `legacy/web-prototype/`. Git reported 100% similarity for all five staged renames.
- Reran the characterization harness against the relocated Python source: 7 functional passes, 10 reproduced limitations and 0 unconfirmed observations, matching the baseline.
- Updated the active documentation paths and preserved the original audit as a historical snapshot.

### Verification and lessons
- `git mv` stages file moves; rename detection records the relationship between old and new paths.
- Characterization checks help detect changes in observed behavior after restructuring, but do not prove the absence of every regression.
- The legacy journal path depends on the current working directory. Continue using fictional data and launch from the repository root.
- Final post-move journal verification and the transition commit are pending. No new Embralen features were implemented in this step.
