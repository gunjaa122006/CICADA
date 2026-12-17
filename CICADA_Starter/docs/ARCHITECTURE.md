# CICADA — Proposed Technical Architecture

> **Document Status:** `PROPOSED ARCHITECTURE [PLANNED]` — Design blueprint only.  
> **Project:** CICADA (*Contextual Intelligence for Cybersecurity, Adaptive Detection and Autonomous Defence*)  
> **Version:** `0.1.0` | **Last Updated:** `2026-12-18`  
> **Target Platform:** Single Windows 11 (64-bit) PC | **Target Language:** Python 3.12 *(current local `.venv` runs Python 3.13.13)*  
> **Important:** Nothing described as `[PLANNED]` in this document has been implemented yet. No placeholder Python modules were created, and existing source code (`cicada.py`, `test_cicada.py`) remains untouched.

---

## 1. Current Synthetic Prototype vs. Proposed Final Architecture

To maintain strict transparency and academic integrity, the table below separates what **actually exists today** in Milestone 0 (`[IMPLEMENTED — TOY PROTOTYPE]`) from the **proposed target system** (`[PLANNED]`).

| Architectural Area | Current Synthetic Prototype (`v0.1.0`) `[IMPLEMENTED]` | Proposed Final Architecture `[PLANNED]` |
|---|---|---|
| **Runtime Form** | Single-file CLI script (`cicada.py`, 44 lines) with hardcoded `NORMAL` and `EVENTS` lists. | Modular, local-first Windows desktop Python application with clear separation of collection, storage, decision, UI, and evaluation layers. |
| **Data Sources** | 4 synthetic in-memory tuples (`A`, `B`, `C`, `D`) representing one abstract activity count. | Validated synthetic JSON fixtures (`data/demo.json`), opt-in non-recursive practice-folder count collector, and fixed read-only Windows Defender status summaries (kept strictly separate from simulated sources). |
| **Event Validation** | None; assumes chronological tuples and valid types. | Dedicated schema validator rejecting negative counts, duplicate IDs, out-of-order timestamps, malformed types, and unsupported fields. |
| **Storage / Memory** | In-memory Python lists only; nothing persists after exit. | Local SQLite database (`events`, `incidents`, `incident_event`, `feedback`, plus later baseline/permission/evaluation tables) with idempotent imports. |
| **Behavioural Baselines** | Hardcoded 30-sample lists for `"backup"` and `"editor"`; `3 * max(1, median)` vs. fixed `15`. | Per-context / per-folder baseline engine using only earlier user-approved windows, explicit learning state (`< 30` samples), frozen training during evaluation, and configurable multiplier (`3x` experimental). |
| **ML Anomaly Detection** | None. | Optional, lightweight, local numeric anomaly scorer providing **advisory** scores only (never overriding deterministic urgent warnings). |
| **Decision Engine** | 15-line `review()` function mixing thresholding, grouping, and message formatting. | Independent deterministic decision engine combining explicit urgent rules, statistical thresholds, and optional advisory ML scores into structured, evidence-linked decisions. |
| **Resource Scheduling** | None. | Resource-adaptive scheduler monitoring available RAM/CPU/busy state to throttle or skip optional ML/LLM tasks while keeping core deterministic checks running. |
| **Incident Correlation** | Inline 5-minute same-app grouping for non-urgent cards in `review()`. | Dedicated evidence-preserving correlator linking raw event IDs to incident records in SQLite without ever suppressing or merging urgent alerts. |
| **Intent Recognition** | Exact string match (`review`, `fixed`, `busy`, `explain`, `quit`). | Two-tier local router: deterministic phrase/synonym rules plus a separate compact local classifier with ambiguity rejection; **never** executes shell commands. |
| **Language Model** | None. | Optional, disabled-by-default local LLM adapter receiving redacted numeric facts only, with strict timeouts, zero tool calls, and instant template fallback. |
| **Notifications & UI** | Plain console text; `busy` manually shortens one sentence. | Tkinter desktop view (Replay, Fixed, Busy, Details, Pause) with permanent synthetic/source banner, grouped IDs, and visible threshold math. |
| **Permissions** | None needed (fully offline, synthetic). | Explicit opt-in, read-only, revocable permission registry; no administrator elevation; never disables OS security controls. |
| **Evaluation** | 6 unit tests in `test_cicada.py` (`Ran 6 tests in 0.002s, OK`). | Reproducible replay evaluator comparing fixed vs. personal and grouped vs. ungrouped policies with independent labels and separate missed-urgent / duplicate-card metrics. |

---

## 2. Core Architectural Principles

This architecture directly enforces the 12 core principles from `PROJECT_CONTEXT.md`:

1. **Local-first operation** — All collection, storage, detection, and optional inference stay offline on one Windows 11 PC.
2. **Python-based modular architecture** — Small, cohesive modules relying primarily on the Python standard library (`sqlite3`, `tkinter`, `statistics`, `json`, `unittest`, `pathlib`).
3. **No mandatory commercial AI API** — Zero cloud dependencies or paid LLM endpoints.
4. **No mandatory external agent framework** — Plain, inspectable Python control flow instead of opaque agent frameworks.
5. **Independent decision-making logic** — Security thresholds, urgency handling, and correlation run in deterministic Python code, not inside an LLM prompt.
6. **Locally maintained behavioural data** — Events, baselines, and feedback are stored only in Git-ignored local paths.
7. **Replaceable and optional language models** — Language models sit behind a strict adapter interface, disabled by default, with a deterministic template always available.
8. **Evidence-based security decisions** — Every alert links directly to source event IDs, counts, medians, thresholds, or source warnings.
9. **Resource-aware inference** — Designed for consumer laptops (e.g., ~13.8 GiB usable RAM with tight live headroom and an integrated 2 GiB VRAM GPU) so optional ML/LLM work never starves the system.
10. **Transparent user permissions** — All host reads are strictly opt-in, read-only, scoped, and immediately pausable.
11. **No execution of arbitrary model-generated commands** — Neither user text nor model output is ever passed to a shell, subprocess command string, `eval`, or `exec`.
12. **Preserve operating system security protections** — CICADA never disables, weakens, or modifies Windows Defender, Firewall, or UAC.

---

## 3. Architecture and Workflow Diagrams

### 3.1 Overall Architecture (`[PLANNED]`)

```mermaid
flowchart TB
    subgraph UI["User Interface and Interaction Layer"]
        GUI["Desktop UI - Tkinter (PLANNED)"]
        CLI["Starter CLI - cicada.py (IMPLEMENTED TOY)"]
        INTENT["Natural Language Intent Recognition (PLANNED)"]
    end

    subgraph GOV["Governance and Resource Control"]
        PERM["Permission Management (PLANNED)"]
        SCHED["Resource-Adaptive Scheduling (PLANNED)"]
    end

    subgraph CORE["Core Decision and Analytics Layer"]
        VALID["Event Validation and Normalization (PLANNED)"]
        BASE["Statistical Baseline Engine (PLANNED)"]
        ML["ML Anomaly Detection - Advisory (PLANNED)"]
        DEC["Independent Decision Engine (PLANNED)"]
        CORR["Incident Correlation (PLANNED)"]
        NOTIF["Explainable Security Notifications (PLANNED)"]
    end

    subgraph OPT["Optional Explanation Plugin - Disabled by Default"]
        LLM["Optional Local LLM Adapter - Redacted Facts Only (PLANNED)"]
    end

    subgraph DATA["Local Data and Evaluation Layer"]
        DB["Local SQLite Memory (PLANNED)"]
        DSET["Behavioural Dataset Management (PLANNED)"]
        EVAL["Experimental Evaluation Framework (PLANNED)"]
    end

    subgraph COLLECT["Read-Only Input Adapters"]
        JSON["Synthetic JSON Fixtures (PLANNED)"]
        FOLD["Opt-In Practice Folder Collector (PLANNED)"]
        DEF["Read-Only Windows Defender Reader (PLANNED)"]
    end

    JSON --> VALID
    FOLD --> PERM
    DEF --> PERM
    PERM --> VALID

    VALID --> DB
    DB --> DSET
    DSET --> BASE
    DSET --> ML

    VALID --> DEC
    BASE --> DEC
    SCHED -.->|"budget gate"| ML
    ML -.->|"advisory score"| DEC

    DEC --> CORR
    CORR --> DB
    CORR --> NOTIF

    SCHED -.->|"budget gate"| LLM
    NOTIF -.->|"redacted numeric facts"| LLM
    LLM -.->|"optional phrasing or fallback"| NOTIF

    NOTIF --> GUI
    GUI --> INTENT
    INTENT --> DEC
    INTENT --> DB
    GUI --> PERM

    DB --> EVAL
    DEC --> EVAL
    CORR --> EVAL
```

### 3.2 Data Processing Workflow (`[PLANNED]`)

```mermaid
flowchart LR
    S["Source Event - Synthetic / Practice Folder / Defender"] --> P{"Permission & Pause Check"}
    P -->|"Paused or Denied"| DROP["Skip Safely & Log Status"]
    P -->|"Allowed"| V["Validate & Normalize Schema"]
    V -->|"Invalid"| REJ["Reject with Explicit Reason"]
    V -->|"Valid"| DBW["Idempotent Write to SQLite events"]
    DBW --> B["Load Approved Baseline Context"]
    B --> D["Independent Decision Engine"]
    D --> C["Evidence-Preserving Incident Correlation"]
    C --> DBI["Persist incidents & incident_event Links"]
    DBI --> N["Explainable Notification Builder"]
    N --> UI["Render in Desktop UI / CLI"]
```

### 3.3 User Command Workflow (`[PLANNED]`)

```mermaid
sequenceDiagram
    participant U as User
    participant UI as Desktop UI / CLI
    participant IR as Local Intent Recognition
    participant ENG as Decision & Query Layer
    participant DB as Local SQLite Memory
    participant EXP as Explainable Notifications
    participant LLM as Optional Local LLM Adapter

    U->>UI: Enters text query or clicks control
    UI->>IR: Pass raw user text (never to shell)
    alt Exact rule or high-confidence compact intent
        IR-->>UI: Fixed intent enum (status / explain / history / compare)
        UI->>ENG: Dispatch fixed Python handler
        ENG->>DB: Read validated events, incidents, baselines
        DB-->>ENG: Structured evidence records
        ENG->>EXP: Build deterministic template explanation
        opt LLM enabled AND resource budget allows
            EXP->>LLM: Send redacted numeric facts only
            alt Response within timeout
                LLM-->>EXP: Plain-language phrasing (no tools)
            else Timeout / unavailable / error
                LLM-->>EXP: Unavailable -> fallback to template
            end
        end
        EXP-->>UI: Evidence-backed response + source/model label
        UI-->>U: Display answer clearly
    else Ambiguous or unsupported request
        IR-->>UI: Reject safely with supported intents list
        UI-->>U: Prompt user to clarify (zero actions executed)
    end
```

### 3.4 Machine Learning Workflow (`[PLANNED]`)

```mermaid
flowchart TD
    RAW["SQLite Historical Records"] --> SPLIT["Strict Temporal Split & Label Isolation"]
    SPLIT -->|"Approved Training Windows Only"| FEAT["Numeric Feature Extraction (Counts, Deltas, Context Alias)"]
    SPLIT -->|"Held-Out Evaluation Split (Frozen)"| EVALSET["Frozen Evaluation Dataset"]

    FEAT --> FIT["Offline Model Fit (Compact Local Scorer / Intent Classifier)"]
    FIT --> ART["Versioned Local Model Artifact + Metadata"]

    LIVE["Live / Replay Validated Event"] --> GATE{"Resource-Adaptive Gate & Enabled?"}
    GATE -->|"No / Tight RAM / Disabled"| SKIP["Skip ML - Use Statistical & Rule Path Only"]
    GATE -->|"Yes"| INF["Local Inference (Strict Timeout)"]
    ART --> INF
    INF --> SCORE["Bounded Advisory Anomaly Score"]
    SCORE --> DEC["Independent Decision Engine (Never Overrides Urgent Rules)"]

    EVALSET --> BENCH["Offline Benchmark vs. Statistical & Fixed Baselines"]
    ART --> BENCH
    BENCH --> REP["Saved Reproducible Metrics (Separate Missed Urgent & Duplicates)"]
```

### 3.5 Database Relationships (`[PLANNED]`)

> *Note:* `EVENTS`, `INCIDENTS`, `INCIDENT_EVENT`, and `FEEDBACK` are the core Milestone 2 tables (`NEXT.md` Task 2). `BASELINES`, `PERMISSIONS`, and `EVALUATION_RUNS` are planned extensions for later milestones.

```mermaid
erDiagram
    EVENTS ||--o{ INCIDENT_EVENT : "referenced_by"
    INCIDENTS ||--o{ INCIDENT_EVENT : "groups"
    INCIDENTS ||--o{ FEEDBACK : "receives"
    EVENTS ||--o{ FEEDBACK : "approved_or_flagged_via"

    EVENTS {
        string event_id PK
        string source_type
        string context_id
        int timestamp_minute
        int activity_count
        bool is_urgent
        string raw_status
        datetime ingested_at
    }

    INCIDENTS {
        string incident_id PK
        string source_type
        string context_id
        int window_start_minute
        int window_end_minute
        bool is_urgent
        string policy_mode
        float threshold_used
        string reason_summary
        datetime created_at
    }

    INCIDENT_EVENT {
        string incident_id FK
        string event_id FK
        int sequence_order
    }

    FEEDBACK {
        int feedback_id PK
        string incident_id FK
        string event_id FK
        string verdict
        bool approve_for_baseline
        datetime recorded_at
    }

    BASELINES {
        string baseline_id PK
        string source_type
        string context_id
        int sample_count
        float median_value
        float multiplier_k
        bool is_ready
        datetime updated_at
    }

    PERMISSIONS {
        string capability_key PK
        bool is_enabled
        string scope_alias
        bool read_only
        datetime updated_at
    }

    EVALUATION_RUNS {
        string run_id PK
        string policy_name
        bool grouped_mode
        int missed_urgent_count
        int duplicate_card_count
        int missing_data_count
        datetime executed_at
    }
```

### 3.6 Decision-Making Workflow (`[PLANNED]`)

```mermaid
flowchart TD
    E["Validated Normalized Event"] --> U{"Is Urgent Source Warning?"}
    U -->|"Yes"| URG["Create Standalone Urgent Incident (Never Suppressed / Never Merged)"]
    U -->|"No"| MODE{"Policy Mode?"}

    MODE -->|"Fixed Policy"| FIX["Threshold = Fixed Constant (e.g., 15)"]
    MODE -->|"Personal Policy"| CTX{"Approved Samples >= 30 for Context?"}

    CTX -->|"No - Learning or Unseen"| FALL["Mark Learning State & Use Safe Fallback Threshold"]
    CTX -->|"Yes"| STAT["Threshold = k * max(1, median) (k=3 Experimental)"]

    FIX --> CMP{"Count >= Threshold?"}
    FALL --> CMP
    STAT --> CMP

    CMP -->|"No"| MLCHK{"Optional ML Advisory Flag Above Cutoff?"}
    MLCHK -->|"No or ML Disabled"| NORM["No Alert - Record Normal Event"]
    MLCHK -->|"Yes"| ADV["Emit Low-Confidence Advisory Card (Clearly Labeled)"]

    CMP -->|"Yes"| CORR{"Open Non-Urgent Incident for Same Context & 0 <= dt < 5 min?"}
    CORR -->|"Yes"| MERGE["Append Event ID to Existing Incident & Preserve Evidence Link"]
    CORR -->|"No"| NEW["Create New Incident Card with Threshold Evidence"]

    URG --> BUSY{"Busy Mode Active?"}
    MERGE --> BUSY
    NEW --> BUSY
    ADV --> BUSY

    BUSY -->|"Yes"| SHORT["Shorten Detail Text (Keep Urgent & IDs Intact)"]
    BUSY -->|"No"| FULL["Include Full Evidence & Recommended Review Text"]
```

---

## 4. Detailed Component Specifications

Each of the 15 proposed components below is tagged with its genuine implementation status (`[PLANNED]` unless explicitly noting the toy Milestone 0 predecessor in `cicada.py`).

---

### Component 1: System Information Collection
- **Status:** `[PLANNED]`
- **Purpose:** Gather strictly bounded, read-only, opt-in local signals without modifying OS settings or scanning personal files. Covers three isolated inputs: (a) synthetic JSON replay files, (b) an opt-in non-recursive practice-folder file-count poller (once per minute, dummy files only), and (c) a fixed local read-only Windows Defender status/recent-detection summary adapter.
- **Input:** User-selected practice directory path (stored via alias), polling interval (default 60s), pause state, and read-only Defender query trigger.
- **Output:** Raw candidate event records tagged with explicit `source_type` (`synthetic`, `practice_folder`, `defender_readonly`), timestamp, and numeric metric or status summary.
- **Dependencies:** Component 13 (Permission Management), Python standard library (`pathlib`, `time`, `subprocess` with fixed argument lists—never shell strings or user text—for read-only Windows Defender queries).
- **Failure handling:** If the practice folder is deleted/unreadable, or Windows Defender status is inaccessible due to permissions or disabled service, emit an explicit `"unavailable"` status record, pause that collector cleanly, and never crash the application or request elevation.
- **Privacy considerations:** Never traverses directories recursively; stores only absolute count deltas and timestamps (not file names or contents) for the practice folder; strictly separates simulated and live sources; never reads personal folders without explicit opt-in selection.
- **Proposed implementation phase:** Milestone 4 (Practice Folder Collector) and Milestone 6 (Read-Only Windows Defender Reader).
- **Testing strategy:** Unit tests using temporary practice directories (`tempfile.TemporaryDirectory`) with dummy files, verifying non-recursion, pause-stop behaviour, simultaneous add/delete limitation documentation, and mocked Windows Defender responses (available, empty, permission denied, service unavailable).

---

### Component 2: Event Validation and Normalization
- **Status:** `[PLANNED]`
- **Purpose:** Enforce a strict data contract at the ingestion boundary so corrupted, malformed, duplicate, or out-of-order inputs never pollute baselines, SQLite storage, or security decisions.
- **Input:** Raw event dictionaries from JSON fixtures or read-only collectors.
- **Output:** Immutable, normalized event objects conforming to a canonical schema (`event_id`, `source_type`, `context_id`, `timestamp_minute`, `activity_count`, `is_urgent`), or structured validation error objects.
- **Dependencies:** Python standard library (`json`, `dataclasses`, `typing`).
- **Failure handling:** Reject invalid records atomically with clear, beginner-friendly error messages specifying which rule failed (negative count, repeated ID, out-of-order timestamp, wrong type, missing required field, or unsupported extra field). Never silently coerce invalid data into guesses.
- **Privacy considerations:** Strips or rejects unexpected/unrecognized fields so accidental personal metadata cannot enter storage; redacts raw filesystem paths into folder aliases before normalization.
- **Proposed implementation phase:** Milestone 1 (Validated JSON Event Reader with `data/demo.json`).
- **Testing strategy:** Focused `unittest` suite testing valid synthetic replay (matching `cicada.py` output byte-for-byte) plus negative test cases for negative counts, duplicate IDs, non-monotonic timestamps, extra unsupported keys, missing keys, and non-integer counts.

---

### Component 3: Local SQLite Memory
- **Status:** `[PLANNED]`
- **Purpose:** Provide durable, offline, single-file relational persistence on the user's PC for events, incidents, incident-to-event evidence links, user feedback, and later baseline/permission/evaluation records.
- **Input:** Normalized events, correlated incidents, evidence links, user feedback verdicts, and read/query parameters.
- **Output:** Persisted rows, idempotent write receipts, and structured query results that survive application restarts.
- **Dependencies:** Python standard library (`sqlite3`, `pathlib`).
- **Failure handling:** Wrap writes in transactions with rollback on error; enforce primary/unique constraints (`event_id`, composite `(incident_id, event_id)`) so repeated imports are idempotent; handle locked/missing database files gracefully with clear user messaging and schema migration checks.
- **Privacy considerations:** Database files (`*.db*`, `*.sqlite*`) are excluded by `.gitignore`, stored only locally in a dedicated project/local data folder, and never uploaded or synced.
- **Proposed implementation phase:** Milestone 2 (Core `events`, `incidents`, `incident_event`, `feedback` tables), extended in Milestones 5 and 8.
- **Testing strategy:** `unittest` using temporary on-disk SQLite databases (to verify persistence across closed/reopened connections), testing idempotent re-imports, foreign-key integrity, restart durability, and corrupted-input rollback.

---

### Component 4: Behavioural Dataset Management
- **Status:** `[PLANNED]`
- **Purpose:** Curate clean, versioned, source-separated behavioural histories for baseline fitting and evaluation while preventing data leakage between training windows and evaluation runs.
- **Input:** Persisted events and user feedback verdicts from Component 3 (Local SQLite Memory), plus freeze/split flags.
- **Output:** Filtered, source-isolated sequences of approved historical windows per `context_id` / folder alias, and frozen evaluation splits with independent labels.
- **Dependencies:** Component 3 (Local SQLite Memory).
- **Failure handling:** If a context has fewer than 30 approved samples, return an explicit `"learning"` metadata state rather than fabricating samples; if training is frozen during evaluation, reject any write/update attempts to the baseline sample pool.
- **Privacy considerations:** Keeps synthetic datasets, practice-folder deltas, and Defender summaries in separate logical partitions; stores folder aliases rather than full personal paths; excludes `private/` and `data/private/` from Git.
- **Proposed implementation phase:** Milestone 4 (history separation) and Milestone 5 (approved earlier windows & training freeze), finalized in Milestone 8 (independent evaluation splits).
- **Testing strategy:** Unit tests verifying that unapproved or future windows never leak into earlier baselines, application events never mix with practice-folder metrics, and freeze mode blocks baseline updates during evaluation.

---

### Component 5: Statistical Baseline Engine
- **Status:** `[TOY PROTOTYPE IN cicada.py; FULL MODULE PLANNED]`
- **Purpose:** Compute transparent, explainable, per-context behavioural thresholds from approved local history without requiring heavy ML models.
- **Input:** Approved historical activity counts for a given `(source_type, context_id)` and configurable experimental multiplier `k` (default `3.0`).
- **Output:** Baseline assessment containing `sample_count`, `status` (`learning` if `< 30` approved samples, `ready` if `>= 30`), `median`, `threshold` (`k * max(1, median)` when ready, or safe fallback when learning/unseen), and human-readable formula trace.
- **Dependencies:** Component 4 (Behavioural Dataset Management), Python standard library (`statistics.median`).
- **Failure handling:** Handles empty histories (unseen contexts) and zero-median histories safely via `max(1, median)` and explicit fallback thresholds; rejects non-positive multipliers `k <= 0` with a configuration error.
- **Privacy considerations:** Operates solely on numeric activity counts and context aliases; retains no personal content.
- **Proposed implementation phase:** Milestone 5 (Per-Folder Baseline Learning with 30-sample gate, zero-median & unseen-context handling, experimental `3x` parameter).
- **Testing strategy:** Unit tests covering `< 30` learning state, exact boundary at 29 vs. 30 samples, zero-median series (e.g., all zeros), unseen context fallback, varying experimental multipliers `k`, and frozen-mode invariance.

---

### Component 6: Machine Learning Anomaly Detection
- **Status:** `[PLANNED — Post-Semester / Optional Research Extension]`
- **Purpose:** Complement deterministic statistical thresholds with a lightweight, locally trained anomaly scorer (e.g., compact tree/distance/z-score-ensemble or small scikit-learn model once approved) capable of spotting multi-feature or temporal drift patterns beyond a single scalar median.
- **Input:** Numeric feature vectors from Component 4 (counts, deltas, window timing, baseline ratios) and resource permission from Component 8.
- **Output:** Bounded advisory anomaly score (`0.0` to `1.0`), model status (`active`, `skipped_resource_limit`, `not_installed`), and top contributing numeric features.
- **Dependencies:** Component 4 (Behavioural Dataset Management), Component 8 (Resource-Adaptive Scheduling); any external ML package requires explicit user approval before installation.
- **Failure handling:** If no ML package or trained artifact is installed, or if inference fails/times out, return `status="unavailable"` and let the Independent Decision Engine proceed cleanly using statistical and rule-based detection alone.
- **Privacy considerations:** Trained strictly locally on numeric behavioural features; never transmits training data or feature vectors off-device.
- **Proposed implementation phase:** Post-Milestone 8 / Optional Research Extension (kept strictly separate from Milestone 0–5 statistical baselines so zero unnecessary ML packages are installed early).
- **Testing strategy:** Offline unit and benchmark tests using synthetic normal vs. injected-anomaly sequences, verifying deterministic seeding, missing-library fallback, timeout handling, and strict non-interference with urgent rule alerts.

---

### Component 7: Independent Decision Engine
- **Status:** `[TOY PROTOTYPE IN cicada.py; FULL MODULE PLANNED]`
- **Purpose:** Serve as the single authoritative, deterministic decision-maker for whether an event warrants an alert, what policy produced the threshold, and why—completely independent of any language model.
- **Input:** Normalized event (Component 2), policy mode (`personal` vs. `fixed`), statistical baseline result (Component 5), and optional advisory ML score (Component 6).
- **Output:** Structured `DecisionRecord` containing `alert_triggered`, `is_urgent`, `policy_mode`, `threshold_used`, `formula_explanation`, `evidence_event_id`, and `advisory_signals`.
- **Dependencies:** Component 2 (Validation), Component 5 (Statistical Baseline Engine), optional Component 6 (ML Anomaly Detection).
- **Failure handling:** Urgent source warnings **always** trigger an alert regardless of threshold, baseline readiness, ML errors, or busy mode; if a personalized baseline is unavailable, safely fall back to the fixed threshold and record the fallback reason explicitly.
- **Privacy considerations:** Operates on normalized records and aliases only; never executes commands or modifies OS state based on decisions.
- **Proposed implementation phase:** Milestone 1 (extract/preserve Milestone 0 parity), extended in Milestones 5, 6, and 8.
- **Testing strategy:** Deterministic truth-table unit tests covering personal vs. fixed modes, exact threshold boundary (`count == limit` vs. `count == limit - 1`), urgent override at count `0`, learning-state fallback, and advisory ML failure isolation.

---

### Component 8: Resource-Adaptive Scheduling
- **Status:** `[PLANNED — Lightweight Gate in Milestone 9; Full Adaptive Scheduler in Post-Semester Extension]`
- **Purpose:** Protect responsiveness on a single consumer Windows PC (where live free RAM can drop below 500 MiB under multitasking and the GPU shares system memory) by gating heavy optional workloads (ML inference, optional local LLM explanations, background polling) according to real-time resource budgets.
- **Input:** Lightweight OS resource snapshots (free RAM, CPU load), user pause/busy state, and task priority class (`critical_deterministic`, `background_poll`, `optional_ml`, `optional_llm`).
- **Output:** Scheduling decision (`run`, `defer`, `skip_to_fallback`) plus configured timeout/concurrency budget and audit reason.
- **Dependencies:** Python standard library (`ctypes` / Windows `GlobalMemoryStatusEx` read-only call or approved lightweight utility); Component 13 (Permission Management) for pause state.
- **Failure handling:** If resource metrics cannot be queried, default conservatively: **always allow** `critical_deterministic` checks and **skip** heavy optional ML/LLM tasks until metrics recover. Never block urgent alerts waiting on a scheduler check.
- **Privacy considerations:** Reads only aggregate machine capacity counters (free RAM %, CPU load %); never inspects other running processes' private data or window titles.
- **Proposed implementation phase:** Basic timeout/budget guard in Milestone 9; full adaptive RAM/CPU-aware scheduler as a dedicated engineering contribution / post-semester extension.
- **Testing strategy:** Unit tests using mocked resource snapshots (abundant RAM, low free RAM `< 1 GiB`, paused state, unavailable OS query) verifying that deterministic detection always runs while optional LLM/ML tasks gracefully defer or fall back.

---

### Component 9: Incident Correlation
- **Status:** `[TOY PROTOTYPE IN cicada.py; FULL MODULE PLANNED]`
- **Purpose:** Group repeated, related non-urgent alerts within a bounded time window (`0 <= minute - window_start < 5`) into a single incident card to reduce alert fatigue while preserving 100% of underlying event evidence.
- **Input:** Stream of `DecisionRecord` items from Component 7 and currently open incidents from Component 3.
- **Output:** Updated or newly created `IncidentRecord` plus explicit `incident_event` join records listing every grouped `event_id` in chronological order.
- **Dependencies:** Component 7 (Independent Decision Engine), Component 3 (Local SQLite Memory).
- **Failure handling:** Urgent alerts are **never** merged with non-urgent incidents or with each other silently; if persistence of a join link fails, roll back the merge transaction so no event ID is orphaned or lost.
- **Privacy considerations:** Correlates only by `(source_type, context_id, timestamp_minute)` and never merges synthetic events with live/practice events.
- **Proposed implementation phase:** Milestone 2 (SQLite `incidents` & `incident_event` persistence) and Milestone 8 (grouped vs. ungrouped policy evaluation).
- **Testing strategy:** Unit tests verifying exact 5-minute boundary (`dt = 4` groups, `dt = 5` creates new card, matching existing `test_boundary`), urgent isolation (`[B, C]` grouped, `[D]` separate), multi-source non-mixing, and SQLite evidence-link preservation across restart.

---

### Component 10: Natural Language Intent Recognition
- **Status:** `[TOY PROTOTYPE IN cicada.py; FULL MODULE PLANNED]`
- **Purpose:** Translate beginner-friendly natural-language questions into a closed, safe set of supported application intents (`status`, `explain`, `history`, `compare`) without using an external LLM or executing arbitrary text.
- **Input:** Raw user query string from CLI or Desktop UI.
- **Output:** Structured `IntentResult` containing `intent` (one of fixed enum values or `ambiguous`/`unsupported`), `confidence`, `matched_method` (`phrase_rule` vs. `compact_classifier`), and safe extracted parameters (e.g., context alias).
- **Dependencies:** Deterministic phrase/synonym table (standard library) plus a separate compact local text classifier trained on student-written examples (only installed if approved in Milestone 7).
- **Failure handling:** Any low-confidence, multi-intent, or unrecognized query is explicitly rejected as `"ambiguous"` or `"unsupported"` with a helpful list of valid actions—never guessed or forwarded to an OS shell.
- **Privacy considerations:** All parsing and classification run locally in memory; raw user queries are not uploaded and need not be persisted unless opted in for local debugging.
- **Proposed implementation phase:** Milestone 7 (Phrase/synonym router + separate compact classifier evaluated on held-out paraphrases).
- **Testing strategy:** Unit tests for exact commands, synonyms, adversarial/unsafe strings (e.g., `"erase files"`, shell metacharacters `"; calc.exe"`), ambiguous prompts, and held-out paraphrase accuracy evaluation.

---

### Component 11: Optional Local Language Model Adapter
- **Status:** `[PLANNED — Disabled by Default]`
- **Purpose:** Provide an optional, replaceable local adapter that rewrites structured numeric alert facts into friendlier natural-language explanations when a user explicitly enables it and a small local model is available.
- **Input:** Strictly redacted JSON payload of numeric facts only (e.g., `context_alias`, `count`, `median`, `threshold`, `event_count`, `is_urgent`, `busy_mode`) plus timeout budget from Component 8.
- **Output:** Optional prose summary tagged with `source="local_llm"` and latency metadata, or an explicit `Unavailable` status triggering template fallback.
- **Dependencies:** Component 8 (Resource-Adaptive Scheduling), Component 12 (Explainable Security Notifications); optional local model runtime only if separately installed and approved by the user.
- **Failure handling:** Disabled by default; enforces strict wall-clock timeout, prohibits all tool/function calling, rejects empty/malformed responses, and falls back seamlessly to Component 12's deterministic template while clearly labeling model metrics as `"unavailable"` when no model is installed.
- **Privacy considerations:** Receives **only** redacted numeric facts—never file paths, filenames, usernames, raw OS logs, or personal text; strictly local loopback/in-process inference with zero outbound network calls.
- **Proposed implementation phase:** Milestone 9 (Optional Local Explanation Plugin).
- **Testing strategy:** Mock-based unit tests verifying disabled-by-default behavior, payload redaction (asserting no raw paths/PII can pass the adapter boundary), timeout fallback, tool-call prohibition, and explicit `"model metrics unavailable"` reporting when no model is present.

---

### Component 12: Explainable Security Notifications
- **Status:** `[TOY PROTOTYPE IN cicada.py; FULL MODULE PLANNED]`
- **Purpose:** Turn `IncidentRecord` objects into clear, honest, beginner-friendly security cards showing *what* happened, *which* source IDs triggered it, *how* the threshold was calculated, and *what* the uncertainty/limitations are.
- **Input:** `IncidentRecord` (Component 9), baseline formula trace (Component 5), `busy` flag, and optional phrasing from Component 11.
- **Output:** Structured notification card (`title`, `source_banner`, `grouped_ids`, `threshold_math`, `reason`, `detail`, `explanation_source` = `template` or `local_llm`).
- **Dependencies:** Component 9 (Incident Correlation), optional Component 11 (Local LLM Adapter).
- **Failure handling:** Deterministic template rendering is always available and executes first; if Component 11 times out, is disabled, or returns unsafe/contradictory text (e.g., omitting an urgent flag), the deterministic template output is shown unmodified.
- **Privacy considerations:** Displays folder aliases and synthetic/live source badges clearly; never prints sensitive file contents or system credentials.
- **Proposed implementation phase:** Milestone 3 (structured card with grouped IDs & threshold math in UI) and Milestone 9 (template + optional LLM integration).
- **Testing strategy:** Unit tests verifying exact template phrasing, `busy` mode shortening without dropping urgent status or IDs, presence of threshold calculation math, and fallback correctness when LLM adapter fails.

---

### Component 13: Permission Management
- **Status:** `[PLANNED]`
- **Purpose:** Act as the central, transparent gatekeeper for every optional capability (practice-folder polling, Defender read-only summaries, optional local LLM plugin) and global Pause state.
- **Input:** User opt-in/opt-out actions from Desktop UI/CLI, persisted permission flags from SQLite/local config, and capability check requests from collectors/adapters.
- **Output:** Boolean authorization decision (`allowed` / `denied`), active scope alias, and human-readable permission audit summary.
- **Dependencies:** Component 3 (Local SQLite Memory) or local config file.
- **Failure handling:** Fail-closed by default: missing, corrupted, or unreadable permission records default every optional collector and LLM plugin to **disabled** (`False`). Pause immediately halts polling collectors.
- **Privacy considerations:** Enforces explicit opt-in, read-only flags, and zero administrator elevation; exposes every active permission plainly in the UI so there is no hidden background collection.
- **Proposed implementation phase:** Milestone 3 (Pause control), Milestone 4 (Opt-in practice directory consent), Milestone 6 (Defender read-only toggle), and Milestone 9 (LLM disabled-by-default toggle).
- **Testing strategy:** Unit tests verifying default-deny on fresh startup, corrupted-config fail-closed behavior, immediate collector halt on Pause, and rejection of out-of-scope paths.

---

### Component 14: Desktop User Interface
- **Status:** `[PLANNED]`
- **Purpose:** Give beginners a calm, transparent Windows desktop interface to replay synthetic scenarios, compare Fixed vs. Personal policies, toggle Busy mode, inspect Details (grouped IDs + threshold math), Pause collection, and query intents safely.
- **Input:** Notification cards (Component 12), permission/pause state (Component 13), and user clicks/text input.
- **Output:** Interactive Tkinter window with a permanent data-source banner (e.g., `"Synthetic data only | No live protection"`), incident card list, detail pane, control bar (`Replay`, `Fixed`, `Busy`, `Details`, `Pause`), and query box.
- **Dependencies:** Python standard library (`tkinter`), Components 10, 12, and 13.
- **Failure handling:** Keeps UI logic strictly decoupled from decision/storage modules (MVC/controller separation) so background errors surface as non-crashing status messages rather than freezing the window.
- **Privacy considerations:** Always displays an unmistakable banner separating synthetic simulations from opt-in practice or read-only live summaries; never prompts for passwords or admin elevation.
- **Proposed implementation phase:** Milestone 3 (Tkinter Desktop View), extended in Milestones 4, 6, 7, and 9.
- **Testing strategy:** Unit tests on the headless UI presenter/controller logic (state transitions for Replay, Fixed, Busy, Details, Pause, permanent banner invariant) plus controlled Tkinter widget smoke tests where display is available.

---

### Component 15: Experimental Evaluation Framework
- **Status:** `[PLANNED]`
- **Purpose:** Enable rigorous, reproducible university research experiments comparing detection and correlation policies without contaminating results with model outputs or training leakage.
- **Input:** Versioned synthetic/replay datasets with independent ground-truth labels, policy matrix (`fixed` vs. `personal`, `grouped` vs. `ungrouped`), frozen baseline snapshots, and optional model flags.
- **Output:** Reproducible per-session metric reports (JSON/CSV/SQLite summary) reporting **missed urgent events**, **duplicate alert cards**, precision/recall/alert volume, missing-data counts, and explicit `"model metrics unavailable"` markers when no optional model is installed.
- **Dependencies:** Components 2, 3, 4, 5, 7, 9, and Python standard library (`json`, `csv`, `unittest`).
- **Failure handling:** Aborts evaluation runs if ground-truth labels are missing or appear derived from live model outputs, or if baseline training is not frozen; records missing data counts explicitly rather than dropping rows silently.
- **Privacy considerations:** Runs exclusively on synthetic or fully anonymized evaluation fixtures; saves non-sensitive aggregate metrics suitable for `research/` documentation.
- **Proposed implementation phase:** Milestone 8 (Reproducible Replay Evaluator), extended in Milestone 9 for optional explanation metrics.
- **Testing strategy:** Determinism tests (running the same replay twice produces identical metrics), leakage tests (asserting baselines do not mutate during evaluation), and metric-accounting tests verifying missed urgent events and duplicate cards are tracked separately.

---

## 5. Why the Core Application Must Remain Operational Without Optional Language Models

A foundational design rule of CICADA is that **optional language models are strictly an enhancement for phrasing—never a dependency for cybersecurity decisions, storage, correlation, or UI operation**. The core application must remain 100% functional with zero language models installed for five concrete engineering and research reasons:

1. **Deterministic Reliability & Safety:** Security threshold checks (`count >= 3 * max(1, median)`), urgent warning preservation, and 5-minute incident correlation require predictable, repeatable logic. Probabilistic language models can hallucinate numbers, omit urgent warnings, or vary phrasing unpredictably; keeping detection strictly inside Python code guarantees deterministic behaviour.
2. **Hardware & Memory Realism on Consumer Windows PCs:** CICADA targets a single consumer Windows 11 laptop (for example, the project's development machine has ~13.77 GiB usable RAM with tight free headroom during multitasking and an integrated 2 GiB VRAM GPU). A local LLM may be too large to load alongside a browser and IDE, or may be skipped by the Resource-Adaptive Scheduler. Core detection must never fail just because RAM is busy.
3. **Zero Attack Surface for Command Injection:** By forbidding LLMs from participating in control flow or tool execution—and passing only redacted numeric facts when enabled—CICADA eliminates prompt-injection risks where malicious filenames or text could trick a model into running commands or suppressing alerts.
4. **Auditability, Evidence Integrity, and Beginner Trust:** Every security notification must show verifiable evidence (source IDs, counts, medians, and thresholds). Deterministic templates guarantee that even a beginner inspecting an alert without any AI model installed can trace the exact math behind every card.
5. **Clean Scientific Evaluation:** In university research, isolating the effect of personalized baselines and incident correlation (Milestones 5 & 8) requires running reproducible experiments with zero generative-model variance. When no LLM is installed, CICADA continues normally and explicitly labels optional model metrics as `"unavailable"`.

### Graceful Degradation Matrix (`[PLANNED]`)

| Optional LLM State | Core Detection & Correlation | Explanation Output | Reported Model Metrics |
|---|---|---|---|
| **Disabled by default** | Runs normally (100% deterministic) | Deterministic template with numeric evidence | `"Model disabled / unavailable"` |
| **No model installed** | Runs normally (100% deterministic) | Deterministic template with numeric evidence | `"Model metrics unavailable"` |
| **Skipped by Resource Scheduler (low RAM/CPU)** | Runs normally (100% deterministic) | Deterministic template + brief resource-skip note | `"Skipped due to resource budget"` |
| **Inference timeout or runtime error** | Runs normally (100% deterministic) | Automatic instant fallback to deterministic template | `"Fallback triggered (timeout/error)"` |
| **Enabled & healthy** | Runs normally (100% deterministic) | Template evidence + optional redacted-fact phrasing | Latency & fallback count logged locally |

---

## 6. Proposed Engineering Contributions

The proposed architecture structures CICADA around three distinct, testable engineering contributions suitable for semester implementation and academic evaluation:

### 1. Personalized Behavioural Detection (`[TOY PROTOTYPE IN cicada.py; FULL CONTRIBUTION PLANNED]`)
- **Problem Addressed:** Static global thresholds either flood users with false alarms on naturally high-activity tools (e.g., backups) or miss abnormal bursts on normally quiet contexts (e.g., editors or rarely modified practice folders).
- **Proposed Design:** Build per-context / per-folder behavioural baselines strictly from **earlier user-approved windows**, enforce an explicit **30-sample learning period** before activating personalized thresholds, protect against zero-median and unseen-context edge cases via `k * max(1, median)` (keeping `k = 3` as a testable experimental parameter), and freeze baseline updates during evaluation to prevent data leakage.
- **Measurable Outcome:** Quantitatively compare missed urgent events, false positives, and alert volume against fixed-threshold baselines in the Milestone 8 Replay Evaluator.

### 2. Resource-Adaptive Inference (`[PLANNED]`)
- **Problem Addressed:** Local AI security assistants often degrade or freeze consumer laptops by attempting heavy ML/LLM inference when RAM or shared GPU memory is constrained by everyday multitasking.
- **Proposed Design:** Separate latency-critical deterministic detection (sub-millisecond Python rules and statistics) from optional compute-heavy inference (compact anomaly scoring and local LLM explanation) behind a resource-adaptive scheduler. The scheduler inspects aggregate memory/CPU headroom and pause/busy states to enforce timeouts, defer background work, or cleanly fall back to deterministic templates without ever delaying urgent security cards.
- **Measurable Outcome:** Measure end-to-end decision latency, memory footprint, and fallback reliability under simulated normal vs. low-memory resource envelopes.

### 3. Evidence-Preserving Incident Correlation (`[TOY PROTOTYPE IN cicada.py; FULL CONTRIBUTION PLANNED]`)
- **Problem Addressed:** Naive alert systems spam users with duplicate notifications during sustained bursts, while naive deduplication drops raw event records or accidentally swallows high-severity warnings inside low-severity groups.
- **Proposed Design:** Group repeated non-urgent events for the same `(source_type, context_id)` within a bounded time window (`0 <= dt < 5` minutes) into a single incident card while persisting every contributing `event_id` in a normalized SQLite `incident_event` join table—and enforcing a hard invariant that **urgent source warnings are never suppressed or merged into non-urgent incidents**.
- **Measurable Outcome:** Separately report **duplicate card reduction** and **missed urgent events (target: 0)** across grouped vs. ungrouped replay policies, plus verified evidence traceability across restarts.

---

## 7. Scope Boundaries and Non-Goals

- **Design-only deliverable:** This document proposes the architecture only; **no** Python source code, tests, or placeholder modules were created or modified.
- **No premature dependencies:** Do not install ML, NLP, or LLM libraries until their specific milestone is active and explicitly approved by the user.
- **No elevated or destructive actions:** CICADA remains strictly read-only and local-first; it never requests administrator privileges, executes user/model strings, disables Windows security protections, or uploads private files.
