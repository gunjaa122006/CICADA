# PROJECT_CONTEXT.md — CICADA

> **Permanent Project Context for Human Contributors and AI Coding Assistants**  
> Read this file alongside `README.md`, `NEXT.md`, and `CONTRIBUTING.md` before proposing or making changes.  
> **Last updated:** 2026-12-18  
> **Status tags used in this document:** `[IMPLEMENTED]` = genuinely built and verified in this repository; `[PLANNED]` = not yet built (do not claim as working).

---

## 1. Project Identity and Purpose

- **Project Name:** CICADA
- **Full Form:** Contextual Intelligence for Cybersecurity, Adaptive Detection and Autonomous Defence
- **Version:** `0.1.0`
- **Project Type:** University research project (single-PC local prototype)
- **Primary Development Platform:** Windows 11 (64-bit)
- **Target Language:** Python 3.12 *(note: the current local `.venv` runs Python 3.13.13; see Section 7 and Section 14)*
- **Purpose:** Build a local-first AI cybersecurity assistant capable of independent decision-making, behavioural learning, and explainable security analysis—starting from a minimal, offline, synthetic classroom demonstration and progressing step by step through validated, testable milestones.

**Important Safety Notice:** At version `0.1.0`, CICADA is **not** a live security product, antivirus, or malware detector. Do not rely on it for protection.

---

## 2. Problem Statement

Consumer and student Windows PCs face recurring security alerts and background file/application activity that are difficult for non-experts to interpret. Existing commercial assistants and security tools often:

- Rely on cloud APIs or external telemetry, raising privacy concerns around local activity data.
- Use static, one-size-fits-all thresholds that either miss unusual behaviour for quiet apps or generate alert fatigue for busy apps (such as backups).
- Present opaque warnings without clear, evidence-based explanations of *why* an event was flagged.
- Combine unrelated, repeated alerts into noisy notification streams instead of grouped, actionable summaries.
- Couple detection tightly to heavy or proprietary AI frameworks that exceed consumer hardware limits or risk unsafe automated actions.

CICADA explores whether a transparent, modular, local-first assistant can learn simple, user-specific behavioural baselines, group related alerts clearly, explain its reasoning in plain language, and remain safe and resource-aware on a single consumer Windows PC.

---

## 3. Research Objectives

1. **Personalised vs. Fixed Detection (`[IMPLEMENTED]` in toy demo; `[PLANNED]` for real baselines & replay):** Compare fixed activity thresholds against personalised per-context baselines built strictly from earlier approved samples.
2. **Alert Grouping & Urgency Preservation (`[IMPLEMENTED]` in toy demo; `[PLANNED]` for replay evaluation):** Reduce duplicate alert cards using time-window grouping while ensuring urgent source warnings are never suppressed or merged away.
3. **Explainable, Evidence-Based Output (`[IMPLEMENTED]` minimal template; `[PLANNED]` structured & optional local LLM):** Provide plain-language, numeric explanations tied directly to observed evidence and threshold calculations.
4. **Local-First & Privacy-Preserving Design (`[IMPLEMENTED]` offline starter; `[PLANNED]` local SQLite & opt-in collector):** Keep all behavioural data, logs, and optional model inference strictly local without requiring external APIs or uploading personal files.
5. **Safe Human-in-the-Loop Interaction (`[IMPLEMENTED]` exact CLI commands; `[PLANNED]` Tkinter UI & local intent router):** Support intuitive querying (status, explain, busy mode, pause) without ever executing arbitrary user-entered or model-generated commands.
6. **Reproducible Empirical Evaluation (`[PLANNED]`):** Measure missed urgent events, duplicate card counts, and policy trade-offs using independent labels and saved per-session metrics.

---

## 4. Semester Development Scope

The semester scope follows the incremental milestones defined in `NEXT.md`, keeping all data synthetic or strictly bounded to opt-in practice folders:

- **Milestone 0 — Offline Synthetic Starter (`[IMPLEMENTED]`):** Hardcoded synthetic events and baselines (`cicada.py`), exact-command CLI (`review`, `fixed`, `busy`, `explain`, `quit`), and 6 unit tests (`test_cicada.py`).
- **Workspace Initialization (`[IMPLEMENTED]`):** `.venv`, expanded `.gitignore`, `requirements.txt`, `CHANGELOG.md`, `CONTRIBUTING.md`, `docs/`, `research/`, `dev_logs/`, and `PROJECT_CONTEXT.md`.
- **Milestone 1 — Validated JSON Event Reader (`[PLANNED]`):** Copy fixture to `data/demo.json`; add a new validated reader module rejecting negative counts, repeated IDs, out-of-order timestamps, and unsupported fields while matching existing outputs exactly.
- **Milestone 2 — Local SQLite Persistence (`[PLANNED]`):** Separate SQLite store with `events`, `incidents`, `incident_event` links, and `feedback`; synthetic records, idempotent imports, verified across restarts.
- **Milestone 3 — Tkinter Desktop View (`[PLANNED]`):** GUI with Replay, Fixed, Busy, Details, and Pause controls, a permanent synthetic-data banner, grouped source IDs, and visible threshold calculation.
- **Milestone 4 — Opt-In Read-Only Practice Collector (`[PLANNED]`):** Poll file counts once per minute in a user-selected empty practice directory populated with dummy files; store only absolute count change and timestamp; non-recursive; stops on pause; separate history from application events.
- **Milestone 5 — Per-Folder Baseline Learning (`[PLANNED]`):** Baseline per folder alias using only approved earlier windows; show learning state until 30 approved samples; freeze training during evaluation; test zero median and unseen contexts; keep `3x` as an experimental parameter.
- **Milestone 6 — Read-Only Windows Defender Summaries (`[PLANNED]`):** Fixed local read-only interface for Defender status and recent detection summaries; explicit handling of unavailable access; mock-tested; separated from simulated sources; never modifies settings.
- **Milestone 7 — Local Intent Router (`[PLANNED]`):** Route `status`, `explain`, `history`, and `compare` using phrases/synonyms first; reject ambiguous requests; add a separate compact classifier trained on student-written examples and evaluated on held-out paraphrases; never pass text to a shell.
- **Milestone 8 — Reproducible Replay Evaluator (`[PLANNED]`):** Compare fixed vs. personal and grouped vs. ungrouped policies; labels independent of model outputs; save per-session metrics and missing data; report missed urgent events and duplicate cards separately.
- **Milestone 9 — Optional Local Explanation Plugin (`[PLANNED]`):** Disabled by default; consumes redacted numeric facts only; keeps template fallback; times out gracefully; prohibits tool calls; clearly labels model metrics unavailable when no model is installed.

**Explicitly Out of Scope for the Semester:**
- Kernel drivers, filesystem minifilters, or real-time malware blocking (`[PLANNED]` / future only).
- Automatic quarantine, file deletion, or OS policy modification (`[PLANNED]` / future only).
- Multi-device / enterprise fleet management (`[PLANNED]` / future only).
- Mandatory cloud backend or commercial LLM integration (rejected by core architecture).

---

## 5. Future Commercialization Scope

All items below are **`[PLANNED]`** (beyond the current university semester and strictly non-committed):

- Packaged Windows installer with signed binaries and automatic, user-approved updates (`[PLANNED]`).
- Broader read-only OS telemetry adapters with granular user consent controls (`[PLANNED]`).
- Hardware-aware local model management (selecting small quantized local models based on available RAM/CPU/GPU) with zero-model template fallback (`[PLANNED]`).
- Optional encrypted, user-owned local backup/export of behavioural baselines (`[PLANNED]`).
- Formal security audit, adversarial robustness testing, and independent usability studies (`[PLANNED]`).
- Accessibility-compliant desktop interface and optional multi-language explanation templates (`[PLANNED]`).
- Potential expansion to additional desktop operating systems (`[PLANNED]`).

---

## 6. Proposed Architecture

### Core Architectural Principles

Every contributor and AI assistant must uphold all 12 principles:

1. **Local-first operation:** All core functionality runs offline on one Windows PC.
2. **Python-based modular architecture:** Keep components small, decoupled, and easy to test in isolation.
3. **No mandatory commercial AI API:** CICADA must function without paid or cloud AI endpoints.
4. **No mandatory external agent framework:** Avoid heavy third-party agent orchestration frameworks; use clear, plain Python control flow.
5. **Independent decision-making logic:** Detection, thresholding, grouping, and urgency rules live in deterministic Python modules—not inside an LLM prompt.
6. **Locally maintained behavioural data:** Baselines, events, incidents, and feedback stay on the user's machine.
7. **Replaceable and optional language models:** Language models are strictly optional plugins for explanation only, with a deterministic template fallback.
8. **Evidence-based security decisions:** Every alert card must cite concrete event IDs, counts, thresholds, or explicit source warnings.
9. **Resource-aware inference:** Respect consumer hardware constraints (e.g., integrated GPU and shared system RAM); avoid loading large models unnecessarily.
10. **Transparent user permissions:** Any future file-system or OS status reading must be opt-in, read-only, clearly disclosed, and pausable.
11. **No execution of arbitrary model-generated commands:** Never pass user input or model output to a shell, subprocess command string, `eval`, or `exec`.
12. **Preserve operating system security protections:** Never disable, bypass, or weaken Windows Defender, firewall, UAC, or other OS protections.

### Conceptual Module Layout

```text
+-------------------------------------------------------------------+
|                     User Interface Layer                          |
|  - CLI (cicada.py) [IMPLEMENTED]                                  |
|  - Tkinter GUI (Replay/Fixed/Busy/Details/Pause) [PLANNED]        |
|  - Local Intent Router (status/explain/history/compare) [PLANNED] |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                 Core Decision & Explanation Layer                 |
|  - Thresholding, Grouping & Urgency (cicada.py) [IMPLEMENTED]*    |
|  - Adaptive Per-Folder Baseline Learner (30 samples) [PLANNED]    |
|  - Deterministic Template Explainer [IMPLEMENTED]*                |
|  - Optional Local LLM Explanation Plugin (off by default)[PLANNED]|
|  - Reproducible Replay Evaluator [PLANNED]                        |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                    Data & Storage Layer                           |
|  - In-memory synthetic fixtures (cicada.py) [IMPLEMENTED]         |
|  - Validated JSON Event Reader (data/demo.json) [PLANNED]         |
|  - SQLite Store (events/incidents/links/feedback) [PLANNED]       |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|              Input / Telemetry Adapters (Read-Only)               |
|  - Opt-in Practice Folder Count Collector [PLANNED]               |
|  - Windows Defender Read-Only Status Reader [PLANNED]             |
+-------------------------------------------------------------------+
  * Minimal toy prototype only; not real security monitoring.
```

---

## 7. Programming Language and Technology Decisions

| Area | Decision | Status | Rationale |
|---|---|---|---|
| **Language** | Python 3.12 (target); Milestone 0 supports 3.11+ | Target `3.12`; local `.venv` is `3.13.13` | Beginner-friendly, strong standard library, easy to modularise and test. *(See Section 14 for the 3.12 vs. 3.13.13 discrepancy.)* |
| **Platform** | Windows 11 (64-bit) | `[IMPLEMENTED]` | Matches target development PC and Windows Defender milestone. |
| **Virtual Environment** | `.venv` (`venv` module, isolated from system site-packages) | `[IMPLEMENTED]` | Keeps dependencies isolated and reproducible. |
| **Core Logic & Stats** | Python standard library (`statistics`) | `[IMPLEMENTED]` | Zero external installs needed for Milestone 0. |
| **Testing** | Python standard library (`unittest`) | `[IMPLEMENTED]` | Built-in, zero installs, fast (`0.002s` for 6 tests). |
| **Persistence** | SQLite (`sqlite3` standard library) | `[PLANNED]` | Local single-file database, no server process required. |
| **Desktop UI** | Tkinter (`tkinter` standard library) | `[PLANNED]` | Lightweight, bundled with standard Windows Python. |
| **Compact Classifier** | Small local classifier (to be chosen & approved in Milestone 7) | `[PLANNED]` | Only installed when needed and after user approval; no premature ML packages. |
| **Optional Local LLM** | Replaceable local plugin behind strict timeout & redacted input | `[PLANNED]` | Disabled by default; template fallback always works without it. |
| **Version Control** | Git (installed: `2.55.0.windows.3`) | Initialized locally on `main` (no commits yet; no remote configured) | Supports history tracking, research diary commit links, and safe rollback. |

**Dependency Policy:** `requirements.txt` currently lists **zero** third-party packages. Always ask before installing any package, and never install heavy ML/AI libraries unless required by the active milestone.

---

## 8. Development Methodology

CICADA follows a **milestone-driven, test-first-or-alongside, human-supervised iterative workflow** tailored for a beginner developer.

### Development Rules

1. **Work on one milestone at a time:** Implement only what the active task requests; stop after verifying it.
2. **Preserve existing working features:** Keep the original `cicada.py` demo and `test_cicada.py` passing unless a milestone explicitly instructs updating behaviour.
3. **Add tests for every implemented feature:** Every new module, validation rule, or edge case must include focused automated tests.
4. **Document actual results:** Record exact commands run, pass/fail counts, exit codes, and changed files.
5. **Never fabricate data or successful tests:** If something was not run, failed, or is unavailable, say so explicitly.
6. **Distinguish implemented features from planned ones:** Label unbuilt capabilities clearly as `[PLANNED]`.
7. **Explain changes in beginner-friendly language:** State assumptions and plans in plain English, and always provide rollback/undo instructions.

---

## 9. Privacy Requirements

- **Synthetic data first:** All code, tests, fixtures, documentation, screenshots, and logs must use synthetic examples.
- **No personal files or private telemetry:** Do not read, index, display, or commit personal user files, account names, emails, credentials, serial numbers, passwords, API keys, or real host logs.
- **No uploads or external sharing:** Never upload project files, datasets, or logs to external services or push to remote repositories without explicit user action.
- **Local-only behavioural storage:** Any future baselines, practice-folder metrics, and feedback remain strictly inside ignored local paths on the user's PC.
- **Version-control exclusions:** `.gitignore` excludes `private/`, `data/private/`, `datasets/private/`, `*_private.*`, `*.private.*`, `*.db*`, `*.sqlite*`, `*.mdb`, `*.accdb`, `secrets/`, `.secrets/`, `credentials/`, `credentials.json`, `token.json`, `*.token`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `*.jks`, `*.kdbx`, `*.secret`, `*.secrets`, `.env`, `.env.*` (except `!.env.example`), `*.env`, `.venv/`, `venv/`, `env/`, `ENV/`, `.virtualenv/`, personal screenshots (except `screenshots/README.md` and `screenshots/synthetic/`), private research observations, local machine information (`*machine_info*`, `*system_info*`, `*sysinfo*`, `*.nfo`, etc.), Python caches, temporary files (`*.tmp`, `*.temp`, `*.bak`, `*.log`, etc.), and OS temp files.
- **Redacted input for future optional LLM (`[PLANNED]`):** When Milestone 9 is built, the optional local model may receive only redacted numeric facts—never raw file paths, usernames, or private contents.
- **Least privilege:** Never request administrator privileges or disable OS security controls.

---

## 10. Testing Requirements

- **Framework:** Python's built-in `unittest`.
- **Standard command:**
  ```powershell
  .\.venv\Scripts\python.exe -m unittest -v
  ```
- **Regression requirement:** All existing working tests must continue to pass after every change.
- **Focused new tests:** Every new milestone adds focused tests covering happy paths, invalid inputs, and boundary conditions (e.g., negative counts, duplicate IDs, out-of-order timestamps, zero median, unseen contexts, unavailable OS permissions via mocks).
- **No real-system side effects in tests:** Use temporary directories/databases, synthetic fixtures, and mocks (especially for future Windows Defender or collector tests).
- **Honest reporting:** Always report the exact test output, runtime, and exit code. Never mark unrun tests as passing.

---

## 11. Documentation Standards

- **Root documents:**
  - `README.md` — Original Milestone 0 starter instructions and research diary reminder.
  - `NEXT.md` — Ordered list of Milestones 1–9 and AI session prompt.
  - `PROJECT_CONTEXT.md` — This permanent architectural and governance reference.
  - `CONTRIBUTING.md` — Safety, privacy, setup, testing, and research-diary rules.
  - `CHANGELOG.md` — Versioned record of notable changes (Keep a Changelog style).
  - `requirements.txt` — Exact third-party runtime dependencies (currently none).
- **Structured directories:**
  - `docs/` — Project documentation (architecture notes, design decisions, usage guides).
  - `research/` — Non-sensitive research documentation (literature notes, methodology, synthetic evaluation plans, viva prep).
  - `dev_logs/` — Session-by-session development logs and research diary entries.
- **Research diary fields (required for every code/project change):**
  1. Date
  2. Goal
  3. Files created or modified
  4. AI assistance used (if any)
  5. Student's own explanation of the change
  6. Failed and passing tests
  7. Git commit hash (once Git is initialized)
  8. Remaining limitations
- **Clarity:** Write in plain, beginner-friendly language; avoid leaking personal paths or secrets; keep `[IMPLEMENTED]` and `[PLANNED]` tags accurate.

---

## 12. Current Development Status

**As of 2026-12-18 (Version `0.1.0`):**

- **Implemented & Verified:**
  - Environment inspected on Windows 11 Home Single Language 64-bit (26H2, Build `26300`), AMD Ryzen AI 7 350 w/ Radeon 860M (8C/16T), ~13.77 GiB usable RAM, 135.1 GiB free on `C:`, AMD Radeon 860M integrated GPU (2.0 GiB dedicated/reserved), Python `3.13.13`, `pip 26.3.1` (system) / `26.0.1` (`.venv`), Git `2.55.0.windows.3`.
  - Original Milestone 0 starter preserved untouched: `cicada.py` (2,064 bytes), `test_cicada.py` (722 bytes), `README.md` (819 bytes), `NEXT.md` (2,714 bytes).
  - Existing `.venv` verified (Python `3.13.13`, isolated, only `pip 26.0.1` installed).
  - Workspace initialized: `.gitignore` expanded, `requirements.txt`, `CHANGELOG.md`, `CONTRIBUTING.md`, `docs/`, `research/`, `dev_logs/` (each with a short `README.md`), and `PROJECT_CONTEXT.md` created.
  - Original automated test suite verified passing: `6/6` tests `OK` in `0.002s` (exit code `0`) via `.\.venv\Scripts\python.exe -m unittest -v`.
- **Not Yet Implemented (`[PLANNED]`):**
  - Milestones 1 through 9 from `NEXT.md`.
  - Initial Git commit (local `main` repository is initialized; stopping before commit for review).
  - Any live security monitoring, persistence, GUI, collector, intent router, evaluator, or local LLM plugin.

---

## 13. Academic Integrity Requirements

- **Transparent AI disclosure:** Every use of AI coding assistants must be logged honestly in the research diary (`dev_logs/`) for each change.
- **Student understanding & ownership:** The student must read, understand, and write their own plain-language explanation of every change (and prepare for viva questions, as outlined in `NEXT.md`).
- **No fabricated results:** Never invent synthetic-as-real metrics, fake passing tests, fabricated dataset sizes, or unverified citations.
- **Independent evaluation labels (`[PLANNED]`):** In Milestone 8 and any reported experiments, ground-truth labels must remain independent of model/system outputs, and training data must be frozen during evaluation.
- **No unattributed external code:** Cite any external ideas, libraries, datasets, or documentation consulted.
- **Guide approval:** Follow the university Guide's prior approval policy before major design changes or scope expansions.

---

## 14. Known Limitations

- **Toy prototype only:** `cicada.py` uses hardcoded synthetic lists (`NORMAL` and `EVENTS`), single activity type, and chronological input assumption; it provides **no** real security monitoring, malware detection, or protection.
- **Fixed rules in starter:** `busy` is manually selected and only shortens text; the router accepts exact commands only; the `3x` multiplier and 5-minute grouping window are unvalidated demonstration constants.
- **No AI/ML model yet:** There is no classifier, adaptive learner, or language model installed or wired up.
- **Python version mismatch:** Target language is **Python 3.12**, while the local machine currently has **Python 3.13.13** (and CPython 3.11.16) installed; Python 3.12 is not installed. (Milestone 0 works on 3.13.13, but future packages should be checked for compatibility or Python 3.12 installed if required.)
- **No Git commits yet:** A local Git repository has been initialized on `main` (no remote), and `.gitignore` rules are verified live, but the initial commit has not been made yet.
- **Workspace location:** Moved from Downloads to `D:\Projects\CICADA_Starter` with a recreated `.venv` pointing directly to the new location.
- **Memory & GPU snapshot:** During initial inspection, live free RAM was low (~370 MiB of ~13.77 GiB usable, likely due to open apps), and live free GPU memory was not directly reported by standard Windows queries (integrated AMD GPU with 2.0 GiB dedicated/reserved). Future optional local LLM usage must stay resource-aware.
- **`python3` alias on Windows:** Running `python3` triggers the Windows Store shortcut rather than Python; always use `.\.venv\Scripts\python.exe`, `py -3`, or `python`.

---

## 15. Next Development Milestone

**Milestone 1 — Validated JSON Event Reader (`[PLANNED]`, from `NEXT.md` Task 1):**

- Move a copy of the synthetic fixture from `cicada.py` to `data/demo.json` (preserving the original `cicada.py` and `test_cicada.py` behavior).
- Add a validated event reader in a **new module**.
- Reject:
  - Negative activity counts
  - Repeated (duplicate) event IDs
  - Out-of-order timestamps
  - Unsupported fields
- Match existing `cicada.py` outputs exactly when loading the valid synthetic fixture.
- Add focused unit tests for valid and rejected inputs, run the full test suite, and record exact results, rollback instructions, and a viva question.

*(Optional housekeeping before starting Milestone 1, if you choose: initialize Git with `git init` for easy rollback and commit tracking, and/or decide whether to stay on Python 3.13.13 or install Python 3.12.)*
