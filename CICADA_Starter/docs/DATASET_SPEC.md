# CICADA — Synthetic Dataset Specification

> **Document Status:** `PROPOSED DATASET SPECIFICATION [PRE-REGISTRATION DRAFT — NO GENERATOR IMPLEMENTED YET]`  
> **Project:** CICADA (*Contextual Intelligence for Cybersecurity, Adaptive Detection and Autonomous Defence*)  
> **Version:** `0.1.0` | **Date:** `2026-12-18` | **Phase:** Week 1 — Research Preparation  
> **Grounded In:** `PROJECT_CONTEXT.md`, `README.md`, `NEXT.md`, `docs/ARCHITECTURE.md`, `docs/ARCHITECTURE_REVIEW_01.md`, and `docs/RESEARCH_PROTOCOL.md`  
> **Important Notice:** This document specifies the schemas, scenarios, partitions, baseline rules, and acceptance criteria for CICADA's synthetic datasets. **No dataset generator or Python code has been implemented or modified in this step.** All examples are 100% synthetic; no real personal data, private OS telemetry, or malware samples are used.

---

## 1. Purpose and Scope

Following `docs/ARCHITECTURE_REVIEW_01.md` and `docs/RESEARCH_PROTOCOL.md`, CICADA must lock down its **data contract, scenario coverage, ground-truth isolation, and anti-leakage rules** before implementing the Milestone 1 validated reader or the Milestone 8 / Week 3 replay evaluator.

This specification defines:
1. **Three strictly separated datasets:** Demonstration, Development, and Final Held-Out Evaluation.
2. **Twelve required synthetic behavioural scenarios** covering normal variation, edge cases, anomalies, correlation stress tests, and urgent source warnings.
3. **A strict 5-field event schema** (`id`, `minute`, `app`, `count`, `urgent`) fully backward-compatible with `cicada.py`, paired with an **outer session manifest** and a **separate ground-truth label file**.
4. **Chronological splitting, session-level separation, baseline approval lifecycle, and data-leakage prevention controls.**
5. **Proposed acceptance criteria** and concrete **synthetic JSON examples** (valid and invalid).

---

## 2. Three Separate Datasets

All datasets live under versioned subdirectories inside the project workspace (once implemented in later milestones) and must remain strictly isolated in purpose, seeds, and access rules:

| # | Dataset | Proposed Path (`[PLANNED]`) | Purpose | Allowed Uses | Strict Restrictions |
|---|---|---|---|---|---|
| **1** | **Demonstration Dataset** | `data/demo.json` (+ starter reference history) | Exact backward-compatible copy of the **four fictional events** in `cicada.py` (`A`, `B`, `C`, `D`) and starter histories (`backup`, `editor`). | Smoke tests, CLI/UI walkthroughs, Milestone 1 parity verification against `cicada.py`. | **Never** used to tune thresholds or claim research efficacy. |
| **2** | **Development Dataset** | `data/dev/` (`events/`, `manifests/`, `labels/`) | Reproducible, seeded synthetic behavioural sessions covering all 12 required scenarios across multiple contexts and durations. | Reader/evaluator debugging, testing edge cases, selecting provisional parameters (`T_fixed*`, $n \in \{10, 30, 60\}$, $k$, MAD parameters, zero-MAD floor) and locking recall tolerance. | Every parameter choice must be logged; no holdout sessions may appear here. |
| **3** | **Final Held-Out Evaluation Dataset** | `data/holdout/` (`events/`, `manifests/`, `labels/`) | Independent, untouched synthetic sessions generated with disjoint seeds, disjoint session IDs, and independent scenario placements. | **One-time confirmatory evaluation** after freezing code, baseline snapshots, parameters, and recall tolerance. | **Read-only.** Never inspected, tuned against, or modified during development. |

### 2.1 Demonstration Dataset Preservation Rule
The Demonstration dataset **must preserve the exact four fictional events** from `cicada.py` (`EVENTS`), in exact order:
- `("A", 0, "backup", 18, False)`
- `("B", 1, "editor", 9, False)`
- `("C", 2, "editor", 9, False)`
- `("D", 3, "editor", 0, True)`

And for Milestone 0 parity verification, the reference baseline histories remain unchanged:
- `backup`: `[9, 10, 11] * 10` (30 samples, median `10`, 3x threshold `30`)
- `editor`: `[1, 2, 3] * 10` (30 samples, median `2`, 3x threshold `6`)

---

## 3. Required Synthetic Scenarios (12 Scenarios)

Both the **Development** and **Final Held-Out Evaluation** datasets must cover all **12 scenarios** below using synthetic context aliases (never real user applications with private telemetry or personal paths). Development and Holdout must use different random seeds, distinct session IDs, and independent event timings/magnitudes so Holdout is not a renamed copy of Development.

| # | Scenario | Synthetic Behavioural Profile | Primary Research Question / Edge Case Tested | Ground-Truth Labelling Rule |
|---|---|---|---|---|
| **S01** | **Stable low-activity behaviour** | Quiet context (e.g., `editor`, `notes_app`) with steady low counts (e.g., `0`–`4` per minute) across baseline and test windows. | Baseline stability for low-volume apps; verifies personalized thresholds stay quiet during normal low activity. | `benign` (eligible for baseline if in approved history window). |
| **S02** | **Stable high-activity behaviour** | High-volume context (e.g., `backup`, `indexer`) with steady elevated counts (e.g., `12`–`25` per minute) exceeding starter fixed cutoff `15`. | Tests whether fixed global thresholds suffer false alerts on naturally busy apps while personalized baselines adapt. | `benign` (eligible for baseline if in approved history window). |
| **S03** | **Variable normal activity** | Context with broader legitimate variance (e.g., oscillating or wide-spread normal counts such as `2`–`18` around median `9`). | Tests **Median vs. MAD** robustness when normal variance is wide (Contribution 1B vs. 1C). | `benign` (eligible for baseline if in approved history window). |
| **S04** | **Legitimate temporary activity bursts** | Brief, benign spikes (e.g., scheduled sync or compile burst lasting 1–3 minutes) occurring in an otherwise stable context. | Stress-tests false-alert resilience ($\text{FABH}_{\text{pre}}$) and exposes over-sensitive thresholds honestly. | `benign` (clearly tagged `benign_burst` in separate label file; **not** silently excluded from false-alert counts). |
| **S05** | **Independently labelled unusual activity** | Scripted anomalous spikes or sustained unusual activity patterns injected at pre-planned intervals using parameters authored independently of detector formulas. | Primary Recall / Precision / F1 evaluation across Comparators 1A, 1B, and 1C. | `anomalous` with explicit `incident_group_id` and written rationale. |
| **S06** | **Previously unseen contexts** | Events arriving for a brand-new context alias (e.g., `new_tool`) with **0** approved historical samples. | Verifies explicit `learning` state and documented fallback threshold (no crashes, no silent skip, matching `test_unknown` boundary checks at 14, 15, 16). | `benign` or `anomalous` per scenario script; flagged `unseen_context` in label metadata. |
| **S07** | **Zero-activity histories** | Context whose entire approved history (or majority of samples) is `0`, yielding $\tilde{x}_c = 0$ and $\text{MAD}_c = 0$. | Tests `max(1, median)` floor in Rule 1B and zero-MAD floor/fallback in Rule 1C without divide-by-zero or zero-threshold collapse. | `benign` baseline history + labelled test events (`0`, `1`, `2`, and scripted anomaly). |
| **S08** | **Gradual behavioural changes** | Slow, progressive shift in activity level across a session (both benign workload growth and slow anomalous ramp). | Tests sensitivity of **frozen** baselines to drift, highlights slow-boiling limitations honestly, and exercises versioned baseline reset workflow. | Explicitly labelled per window (`benign_drift` vs. `anomalous_drift`) in separate scoring sheet. |
| **S09** | **Missing observations** | Intentional gaps in timestamps (e.g., minutes `10` → `15`, skipping `11`–`14`) representing paused or dropped polling windows. | Verifies chronological validator accepts valid forward gaps without zero-filling, `missing_data_count` is logged accurately, and grouping windows measure actual timestamp difference $t - t_{\text{start}}$ rather than row index. | Gap intervals declared in outer manifest (`expected_missing_intervals`); no synthetic fake rows inserted. |
| **S10** | **Repeated notifications** | Sustained multi-event bursts from the same incident (including escalating counts such as `6` followed by `99` within the window, from `ARCHITECTURE_REVIEW_01.md`). | Measures Notification Reduction ($\text{NR}$), Duplicate Cards, and 100% Evidence Retention (preserving `first=6, peak=99, latest=99` and every `event_id`). | All burst events share the **same** `incident_group_id`. |
| **S11** | **Unrelated incidents occurring close together** | Two distinct scripted incidents for the same context separated by short, medium, and long gaps (e.g., 1, 3, 5, 7, 12 minutes). | Directly tests the trade-off across 0, 1, 5, and 10-minute grouping windows by measuring **Incorrect Incident Merges** honestly. | Each distinct episode carries a **different** `incident_group_id` in the separate scoring file. |
| **S12** | **Urgent source warnings** | `urgent: true` events (including `count: 0`, matching `D` in `cicada.py`) AND the escalation boundary probe (`ordinary` at $t=0$, `urgent` at $t=1$, `ordinary` at $t=2$). | Verifies separate Urgent Delivery Invariant (`Missed Urgent = 0`), non-inclusion in learned Precision/Recall, and non-merging across urgent boundaries (3 separate cards). | `urgent_source` with standalone `incident_group_id`; excluded from learned detection counts. |

---

## 4. Event Schema and Data Contract

Per `docs/ARCHITECTURE_REVIEW_01.md` Section 3 & Section 8, the **detector input event file** stays strictly compatible with the 5-field Milestone 0/1 data contract so the starter reader remains simple, pure, and impossible to leak labels into. Session metadata lives in an **outer manifest**, and ground truth lives in a **separate scoring/label file**.

### 4.1 Five-Field Event Schema (Detector Input)

Root structure: a JSON array (`[...]`) of event objects. An empty array `[]` is valid and produces zero cards. Non-array roots (e.g., `{}` or `"text"`) are rejected.

| Field | Required | JSON / Python Type | Validation Rules |
|---|---|---|---|
| `id` | **Yes** | `string` (`str`) | Non-empty, non-blank string; reject leading or trailing whitespace (`s == s.strip() and len(s) > 0`); must be **unique** within the event batch/session; synthetic identifiers only (e.g., `"A"`, `"dev01_e001"`). |
| `minute` | **Yes** | `integer` (`int`, **not** `bool`) | Non-negative integer ($\ge 0$). Must be **non-decreasing** across the array (`minute[i] >= minute[i-1]`). Equal consecutive minutes are allowed and preserve input order. Reject floats (`1.5`), strings (`"1"`), `null`, and booleans (`true`/`false`, since `isinstance(True, int)` is `True` in Python). |
| `app` | **Yes** | `string` (`str`) | Context identifier / synthetic alias. Non-empty, non-blank string; reject leading or trailing whitespace. Must represent a synthetic alias (e.g., `"backup"`, `"editor"`, `"practice_dir_a"`), never a raw personal file path or username. |
| `count` | **Yes** | `integer` (`int`, **not** `bool`) | Non-negative integer ($\ge 0$). Reject negative integers, floats, strings, `null`, and booleans. |
| `urgent` | **Yes** | `boolean` (`bool`) | Strict JSON boolean (`true` or `false`). Reject integers (`0`/`1`), strings (`"true"`), or `null`. |

> **Milestone 1 Compatibility Mapping:** Each validated JSON object maps directly to the Milestone 0 tuple `(event["id"], event["minute"], event["app"], event["count"], event["urgent"])`.

### 4.2 Detailed Specification Rules

- **Required fields:** Every event object must contain **all 5 keys**: `{"id", "minute", "app", "count", "urgent"}`. Missing any key rejects the entire batch.
- **Unsupported fields (Strict Allowlist):** Any key outside the exact 5-field set (e.g., `label`, `is_anomaly`, `incident_group_id`, `session_id`, `username`, `file_path`, `notes`) causes **atomic full-batch rejection**. This structurally enforces both privacy (no stray personal fields) and anti-leakage (no ground-truth labels can sneak into detector input).
- **Atomic full-batch validation & error reporting:** Validate every element (including the last row) before returning any events. On error, raise a clear, indexed, field-specific error (e.g., `Row 3: field 'count' must be a non-negative integer`) **without echoing the full event object** (preventing accidental logging of unexpected strings).
- **Duplicate handling:**
  - *Within a single JSON event batch:* Repeated `id` values are **rejected** by the validator.
  - *Across repeated imports into SQLite (Milestone 2):* Importing the same validated batch/session twice must be **idempotent** (matching primary/unique key `(session_id, id)` or globally unique `event_id` does not create duplicate rows or duplicate incident links).
- **Timestamp ordering:**
  - Monotonically non-decreasing: `minute[i] >= minute[i - 1]` for all $i \ge 1$.
  - Out-of-order timestamps (`minute[i] < minute[i - 1]`) cause full-batch rejection.
  - Equal timestamps (`minute[i] == minute[i - 1]`) are **accepted** and processed in exact input array order.
  - *Timestamp granularity note (linked to `RESEARCH_PROTOCOL.md` Section 9, Assumption 5):* Milestone 0 and Milestone 1 use integer `minute`. If Guide approves second-resolution timestamps for testing 1-minute grouping in Week 3 / Milestone 8, a versioned schema revision (`v2.0.0`, e.g., explicit `timestamp_sec` or integer-minute convention) will be documented separately without breaking the Milestone 1 five-field reader.
- **Missing values:**
  - `null` / `None` or omitted values inside any of the 5 event fields are **rejected** by the validator.
  - Real-world missing polling periods (**Scenario S09**) are represented by **omitting the absent timestamp(s)** from the chronological event array (creating an explicit forward jump in `minute`) and declaring the expected gap intervals in the **outer session manifest** so the evaluator increments `missing_data_count` honestly and never fabricates zero-count rows.
- **Session identifiers (`session_id`):**
  - Stored in the **outer session manifest** (not inside the 5-field event object).
  - Format: `<partition>_<version>_s<NN>` (e.g., `demo_v1_s00`, `dev_v1_s01`, `holdout_v1_s01`).
  - Grouping and open-incident state **must reset cleanly** at every session boundary.
- **Context identifiers (`app`):**
  - Stored in the `app` field of the 5-field event record and catalogued in the outer manifest under `contexts`.
  - Uses synthetic aliases only (e.g., `backup`, `editor`, `sync_service`, `notes_app`, `unseen_tool`, `zero_idle_app`).
  - Future practice-folder metrics (Milestone 4) must remain logically partitioned from application-event contexts via `source_type` in the manifest/database (`synthetic_app` vs. `practice_folder_count` vs. `defender_readonly`).
- **Dataset versions:**
  - Semantic version string `<partition>-<MAJOR>.<MINOR>.<PATCH>` (e.g., `demo-1.0.0`, `dev-1.0.0`, `holdout-1.0.0`).
  - Once `holdout-1.0.0` is generated and frozen, its files are **immutable** (verified by SHA-256 checksum recorded in a top-level dataset manifest). Any future revision requires incrementing the version and logging the reason in `dev_logs/`.
- **Random seeds:**
  - Every generated session records both a `partition_seed` and a deterministic `session_seed` (unsigned integer) in its outer manifest.
  - Disjoint seed ranges prevent overlap:
    - Demonstration (`demo`): `null` (handcrafted exact Milestone 0 fixture; no PRNG).
    - Development (`dev`): reserved integer range `10000`–`19999`.
    - Final Holdout (`holdout`): reserved integer range `50000`–`59999` (chosen only after development freezes, or pre-assigned and sealed until evaluation).
- **Data provenance:**
  - Every outer manifest records: `provenance.origin` (`"synthetic_handcrafted"` or `"synthetic_seeded_generator"`), `provenance.generator_version`, `provenance.created_date`, `provenance.author_role` (`"student"`), `provenance.synthetic_only` (`true`), and `provenance.disclaimer` (explicitly stating that synthetic counts do not represent personal data or real malware telemetry).
- **Label definitions (Separate Scoring File Only):**
  - Stored exclusively in `labels/<session_id>.labels.json`, never in `events/<session_id>.json`.
  - Every event `id` in the session maps to a label entry containing:
    - `event_id`: exact matching `id` from `events/<session_id>.json`.
    - `ground_truth_class`: one of `"benign"`, `"anomalous"`, or `"urgent_source"`.
    - `scenario_tag`: one of `S01`–`S12` (identifying which scenario produced the observation).
    - `incident_group_id`: `null` for `"benign"` events; a non-empty string (e.g., `"inc_dev01_01"`, `"urg_dev01_01"`) for `"anomalous"` and `"urgent_source"` events. Events belonging to the same true incident share the exact same `incident_group_id`; unrelated nearby incidents have distinct IDs.
    - `approved_for_baseline`: boolean (`true` **only** for earlier, complete, normal observations in the designated history prefix; `false` for all anomalies, urgent warnings, uncertain windows, and all evaluation-segment events).
    - `rationale`: short plain-language justification authored independently of any detector formula.
  - Session-level scoring metadata in the label file also includes `benign_duration_hours` (denominator $H_{\text{benign}}$ for FABH) and `expected_attention_intervals` (list of `[start_minute, end_minute]` windows with rationale).

---

## 5. Keeping Ground-Truth Labels Separate from Detector Input

CICADA enforces **three layers of separation** so ground-truth labels can never influence detection, baselines, or grouping:

1. **Filesystem Separation:**
   ```text
   data/
     demo.json                           # Exact 4-event Milestone 0 fixture (5-field array)
     dev/
       dataset_manifest.json             # Partition version, checksums, seed policy
       events/dev_v1_s01.json            # STRICT 5-field event array ONLY (passed to detector)
       manifests/dev_v1_s01.manifest.json# Session metadata, provenance, gaps, history cutoff
       labels/dev_v1_s01.labels.json     # Ground-truth scoring file (passed ONLY to evaluator)
     holdout/
       dataset_manifest.json
       events/holdout_v1_s01.json        # STRICT 5-field event array ONLY
       manifests/holdout_v1_s01.manifest.json
       labels/holdout_v1_s01.labels.json # Ground-truth scoring file (read-only until frozen eval)
   ```
2. **Schema-Level Rejection:** Because the Milestone 1 event reader rejects any key outside `{"id", "minute", "app", "count", "urgent"}`, attempting to feed a labelled JSON file into the detector raises an immediate validation error.
3. **Function Signature Boundary:** Policy functions (`validate`, `score`, `correlate`, `render`) accept **only** validated 5-field events and immutable baseline snapshots. Only the top-level **Evaluator** loads `labels/<session_id>.labels.json` **after** the detector and correlator have produced their final outputs.

---

## 6. Chronological Splitting and Session-Level Separation

### 6.1 Chronological Splitting (Within Each Session)
- Events inside every session are ordered strictly by non-decreasing `minute`. Random row-level train/test shuffling is **strictly prohibited** because time-series security events have temporal autocorrelation and grouping windows.
- Each session with historical warm-up is divided at an explicit chronological boundary `baseline_cutoff_minute` (recorded in the outer session manifest):
  - **History Prefix (`minute < baseline_cutoff_minute`):** Contains only earlier, complete observations from which student/script-approved normal samples may populate a context's baseline.
  - **Evaluation Window (`minute >= baseline_cutoff_minute`):** Strictly later observations scored against the **frozen** baseline snapshot. No observation from the evaluation window may ever enter the baseline during evaluation.

### 6.2 Session-Level Separation (Across Sessions and Partitions)
- **Complete session isolation:** An entire session belongs exclusively to `demo`, `dev`, or `holdout`—never split across `dev` and `holdout`.
- **State reset between sessions:** Open incident groups, temporary caches, and per-session counters reset cleanly before starting each new session so events from Session $k$ can never merge with Session $k+1$.
- **Independent generation:** `holdout` sessions use disjoint seeds (`50000`–`59999`), distinct context/timing layouts, and fresh anomaly schedules so tuning on `dev` cannot memorize `holdout` timestamps or exact counts.

---

## 7. Historical Baseline Lifecycle (Approved Normal Observations)

Per `docs/ARCHITECTURE_REVIEW_01.md` (Section 8) and `docs/RESEARCH_PROTOCOL.md` (Section 2), historical baselines follow a strict, auditable lifecycle:

1. **Learning Mode Start:** Every context begins in `learning` state with `0` approved samples and uses the documented fallback rule (defaulting to the fixed fallback threshold until ready).
2. **Strict Eligibility Filter:** An observation may enter a context's baseline pool **only if ALL of the following hold**:
   - It occurred strictly **earlier** than the evaluation cutoff (`minute < baseline_cutoff_minute`).
   - It is a **complete** observation (not a missing-observation gap).
   - It is **non-urgent** (`urgent == false`).
   - It is explicitly marked **normal & approved** (`approved_for_baseline == true` in replay, or explicitly approved by the student in interactive mode). Urgent, anomalous, uncertain, and missing records are always excluded.
3. **History Window Selection (Dev-Only Tuning):** On development sessions only, candidate history lengths $n \in \{10, 30, 60\}$ are compared. Once $n$ is selected and frozen, each context activates its personalized baseline using its **latest $n$ eligible approved observations** once `approved_count >= n`.
4. **Immutable Snapshot Activation:** Activating a baseline creates an **immutable versioned snapshot** (`baseline_snapshot_id`, context alias, $n$, exact sorted/ordered sample values or summary stats, median, MAD, creation timestamp).
5. **Versioned Reset (Drift Handling):** If a user later resets a baseline (e.g., after verified legitimate workload growth in Scenario S08), CICADA creates a **new snapshot version** while retaining the prior snapshot in history for auditability.
6. **Mandatory Freeze During Evaluation:** While any evaluation run executes, baseline writes are disabled (`frozen = true`). Any attempted write during evaluation raises an error and fails the test.

---

## 8. Data Leakage Prevention Controls

| Leakage Risk | Concrete Prevention Control | Verification Method |
|---|---|---|
| **1. Ground-truth label leakage into detector** | Labels live in separate `labels/*.labels.json`; event reader enforces strict 5-field allowlist. | Unit test verifying event JSON with extra `"label"` or `"ground_truth_class"` key is rejected atomically. |
| **2. Future-to-past temporal leakage** | Strict chronological split (`minute < baseline_cutoff_minute` vs. `>=`); no random row shuffling. | Unit test verifying baseline builder rejects any event with `minute >= baseline_cutoff_minute`. |
| **3. Baseline mutation during evaluation** | Immutable baseline snapshots + explicit `frozen=True` guard during evaluation runs. | Unit test asserting snapshot hash/values before and after replay evaluation are identical. |
| **4. Unapproved / anomalous / urgent history contamination** | Eligibility filter excludes `urgent=True`, `approved_for_baseline=False`, and missing gaps. | Unit test passing mixed normal/urgent/anomalous history and asserting only approved normal samples enter baseline. |
| **5. Development-to-Holdout contamination** | Disjoint folders (`data/dev/` vs. `data/holdout/`), disjoint seed ranges, and holdout sealed until parameters & recall tolerance are frozen in Git/log. | Manifest audit verifying disjoint `session_id`s, disjoint seeds, and pre-holdout freeze commit timestamp. |
| **6. Cross-session grouping carryover** | Grouping state explicitly reset between sessions; `session_id` boundaries enforced by evaluator. | Unit test running two back-to-back sessions with `minute=0` events for the same `app` and asserting zero cross-session merges. |
| **7. Urgent delivery inflating learned metrics** | `ground_truth_class == "urgent_source"` scored exclusively under the separate Urgent Delivery Invariant. | Evaluator unit test asserting adding an `urgent=True` event changes `U_total`/`U_delivered` only, never learned `TP`/`FP`/`FN`. |

---

## 9. Proposed Acceptance Criteria

Before any generated dataset is accepted for Week 2–3 implementation or Week 10–12 frozen evaluation, it must satisfy all criteria below:

1. **Demonstration Parity (`AC-01`):** `data/demo.json` passes the Milestone 1 strict 5-field validator, loads to tuples identical to `cicada.EVENTS`, produces byte-for-byte identical outputs for `review`, `fixed`, and `busy`, and leaves all 6 original `test_cicada.py` tests passing.
2. **Complete Scenario Coverage (`AC-02`):** Both `dev` and `holdout` partitions contain explicit, traceable coverage of **all 12 scenarios (`S01`–`S12`)**, verifiable automatically from `labels/*.labels.json` `scenario_tag` counts.
3. **Zero Schema Violations (`AC-03`):** 100% of event files in `demo`, `dev`, and `holdout` pass strict 5-field validation (exact keys, strict types, non-negative ints, no bools in numeric fields, unique IDs per session, non-decreasing timestamps, no surrounding whitespace).
4. **Negative Validation Coverage (`AC-04`):** A companion invalid-input test fixture set covers at least: negative count, negative minute, boolean in count/minute, non-boolean urgent, duplicate ID, out-of-order minute (including invalid last row), missing required field, extra unsupported field (including `"label"`), leading/trailing whitespace, `null` value, malformed JSON, and non-array root — with 100% rejected atomically.
5. **Ground-Truth Completeness & Separation (`AC-05`):** Every `event_id` in `events/<session_id>.json` has exactly one matching record in `labels/<session_id>.labels.json`, zero label fields exist in `events/`, and `benign_duration_hours` matches the session's benign windows.
6. **Baseline & Anti-Leakage Compliance (`AC-06`):** Every context with an active baseline in evaluation has only `minute < baseline_cutoff_minute` and `approved_for_baseline == true` samples in its snapshot, zero urgent/anomalous records in any baseline, and zero baseline mutations during replay.
7. **Deterministic Reproducibility (`AC-07`):** Re-running the future generator with the same `dataset_version` and `session_seed` produces byte-identical JSON files (matching SHA-256 checksums in `dataset_manifest.json`).
8. **Privacy & Safety Compliance (`AC-08`):** Automated scan confirms `synthetic_only == true` in all manifests, zero local usernames/personal paths/credentials/real host identifiers appear in any dataset file, and zero executable/malware artifacts exist.
9. **Holdout Independence (`AC-09`):** `holdout` shares zero `session_id`s and zero `session_seed`s with `dev`, and is executed only after a logged freeze of code, parameters, and recall tolerance.

---

## 10. Example Synthetic JSON Records

> All records below are **100% synthetic illustrative examples** conforming to this specification. No actual files in `data/` have been created yet.

### 10.1 Demonstration Dataset (`data/demo.json` — Exact Milestone 0 Fixture)

```json
[
  {"id": "A", "minute": 0, "app": "backup", "count": 18, "urgent": false},
  {"id": "B", "minute": 1, "app": "editor", "count": 9, "urgent": false},
  {"id": "C", "minute": 2, "app": "editor", "count": 9, "urgent": false},
  {"id": "D", "minute": 3, "app": "editor", "count": 0, "urgent": true}
]
```

### 10.2 Example Development Event Batch (`data/dev/events/dev_v1_s01.json` — Excerpt)

Illustrates strict 5-field format covering stable low activity (`S01`), missing observation gap (`S09`: minutes `32`–`33` omitted), repeated escalating burst (`S10`: counts `6` → `99`), unseen context (`S06`: `new_tool`), and urgent escalation boundary (`S12`: ordinary → urgent → ordinary):

```json
[
  {"id": "dev01_e030", "minute": 30, "app": "editor", "count": 2, "urgent": false},
  {"id": "dev01_e031", "minute": 31, "app": "editor", "count": 6, "urgent": false},
  {"id": "dev01_e034", "minute": 34, "app": "editor", "count": 99, "urgent": false},
  {"id": "dev01_e035", "minute": 35, "app": "new_tool", "count": 15, "urgent": false},
  {"id": "dev01_e040", "minute": 40, "app": "editor", "count": 9, "urgent": false},
  {"id": "dev01_e041", "minute": 41, "app": "editor", "count": 0, "urgent": true},
  {"id": "dev01_e042", "minute": 42, "app": "editor", "count": 9, "urgent": false}
]
```

### 10.3 Example Outer Session Manifest (`data/dev/manifests/dev_v1_s01.manifest.json`)

```json
{
  "dataset_version": "dev-1.0.0",
  "partition": "dev",
  "session_id": "dev_v1_s01",
  "events_file": "events/dev_v1_s01.json",
  "labels_file": "labels/dev_v1_s01.labels.json",
  "source_type": "synthetic_app",
  "timestamp_unit": "minute",
  "baseline_cutoff_minute": 30,
  "partition_seed": 10000,
  "session_seed": 10001,
  "contexts": ["editor", "new_tool"],
  "scenario_tags": ["S01", "S06", "S09", "S10", "S12"],
  "expected_missing_intervals": [
    {"start_minute": 32, "end_minute": 33, "reason": "simulated_collector_gap"}
  ],
  "provenance": {
    "origin": "synthetic_seeded_generator",
    "generator_version": "0.1.0-planned",
    "created_date": "2026-12-18",
    "author_role": "student",
    "synthetic_only": true,
    "disclaimer": "Fictional synthetic counts only; not personal data and cannot establish malware detection accuracy."
  }
}
```

### 10.4 Example Separate Ground-Truth Scoring File (`data/dev/labels/dev_v1_s01.labels.json`)

*(Never passed into validator, baseline engine, detector, or correlator — loaded exclusively by the Evaluator.)*

```json
{
  "dataset_version": "dev-1.0.0",
  "session_id": "dev_v1_s01",
  "benign_duration_hours": 0.5,
  "expected_attention_intervals": [
    {
      "incident_group_id": "inc_dev01_01",
      "start_minute": 31,
      "end_minute": 34,
      "context_id": "editor",
      "rationale": "Scripted escalating burst in quiet editor context (magnitudes 6 and 99)."
    },
    {
      "incident_group_id": "urg_dev01_01",
      "start_minute": 41,
      "end_minute": 41,
      "context_id": "editor",
      "rationale": "Standalone urgent source warning; must split surrounding ordinary alerts."
    }
  ],
  "event_labels": [
    {
      "event_id": "dev01_e030",
      "ground_truth_class": "benign",
      "scenario_tag": "S01",
      "incident_group_id": null,
      "approved_for_baseline": false,
      "rationale": "Normal quiet editor activity inside evaluation window (not eligible for frozen baseline)."
    },
    {
      "event_id": "dev01_e031",
      "ground_truth_class": "anomalous",
      "scenario_tag": "S10",
      "incident_group_id": "inc_dev01_01",
      "approved_for_baseline": false,
      "rationale": "Start of scripted escalating burst for editor."
    },
    {
      "event_id": "dev01_e034",
      "ground_truth_class": "anomalous",
      "scenario_tag": "S10",
      "incident_group_id": "inc_dev01_01",
      "approved_for_baseline": false,
      "rationale": "Peak of same scripted burst after 2-minute missing observation gap (S09)."
    },
    {
      "event_id": "dev01_e035",
      "ground_truth_class": "benign",
      "scenario_tag": "S06",
      "incident_group_id": null,
      "approved_for_baseline": false,
      "rationale": "First observation of unseen context; tests learning fallback behaviour."
    },
    {
      "event_id": "dev01_e040",
      "ground_truth_class": "anomalous",
      "scenario_tag": "S12",
      "incident_group_id": "inc_dev01_02",
      "approved_for_baseline": false,
      "rationale": "Pre-escalation ordinary unusual activity."
    },
    {
      "event_id": "dev01_e041",
      "ground_truth_class": "urgent_source",
      "scenario_tag": "S12",
      "incident_group_id": "urg_dev01_01",
      "approved_for_baseline": false,
      "rationale": "Urgent source warning evaluated separately from learned detection."
    },
    {
      "event_id": "dev01_e042",
      "ground_truth_class": "anomalous",
      "scenario_tag": "S12",
      "incident_group_id": "inc_dev01_03",
      "approved_for_baseline": false,
      "rationale": "Post-urgent ordinary unusual activity; must not merge back across urgent boundary."
    }
  ]
}
```

### 10.5 Example Invalid Records (For Negative Validation Tests — Must Be Rejected)

```json
[
  {"id": "bad_neg", "minute": 0, "app": "editor", "count": -1, "urgent": false},
  {"id": "bad_bool_count", "minute": 1, "app": "editor", "count": true, "urgent": false},
  {"id": "bad_extra_label", "minute": 2, "app": "editor", "count": 5, "urgent": false, "label": "benign"},
  {"id": " bad_space ", "minute": 3, "app": "editor", "count": 5, "urgent": false},
  {"id": "bad_null", "minute": 4, "app": "editor", "count": null, "urgent": false},
  {"id": "bad_order", "minute": 2, "app": "editor", "count": 5, "urgent": false}
]
```

*(Each invalid case above should be tested individually in Milestone 1 unit tests—including placing an invalid row as the very last item in an otherwise valid array—to confirm full-batch atomic rejection.)*

---

## 11. Open Decisions Pending Student or Guide Approval

Consistent with `docs/RESEARCH_PROTOCOL.md` Section 9, the following dataset-sizing and formatting choices remain provisional until confirmed by the student and Guide:

1. **Session Counts & Durations:** Target number of sessions per partition (e.g., 6–10 `dev` sessions and 6–10 `holdout` sessions) and total benign hours per session.
2. **Timestamp Resolution for 1-Minute Grouping (`S11` / Comparator 3B):** Whether `dev` and `holdout` remain strictly integer-minute (`minute: 0, 1, 2, ...`, where $[0, 1)$ min merges equal-minute events only) or adopt a documented second-resolution extension in Week 3 / Milestone 8 while keeping `data/demo.json` strictly 5-field integer-minute.
3. **Synthetic Generator Policy:** Confirmation of pure Python standard-library `random.Random(session_seed)` generation (zero external package installs required) before implementing the generator in Week 2/3.
