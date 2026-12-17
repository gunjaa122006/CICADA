# CICADA — Experimental Research Protocol

> **Document Status:** `PROPOSED RESEARCH PROTOCOL [PRE-REGISTRATION DRAFT — PENDING STUDENT & GUIDE APPROVAL]`  
> **Project:** CICADA (*Contextual Intelligence for Cybersecurity, Adaptive Detection and Autonomous Defence*)  
> **Version:** `0.1.0` | **Date:** `2026-12-18` | **Phase:** Week 1 — Research Foundation  
> **Grounded In:** `PROJECT_CONTEXT.md`, `README.md`, `NEXT.md`, `docs/ARCHITECTURE.md`, and `docs/ARCHITECTURE_REVIEW_01.md`  
> **Important Notice:** This protocol defines **how** experiments will be designed, executed, and reported before expanding application code. **Zero experimental results have been collected yet.** No performance improvement is assumed or claimed in advance, and no existing Python source files were modified to produce this document.

---

## 1. Protocol Purpose and Scope

As identified in `docs/ARCHITECTURE_REVIEW_01.md`, establishing the experimental protocol **before** building persistence, UI, collectors, or optional models prevents selection bias, circular evaluation, and retroactive tuning.

This protocol defines rigorous, reproducible, single-PC evaluation procedures for CICADA's **three proposed engineering contributions**:

1. **Personalized Behavioural Anomaly Detection**
2. **Resource-Adaptive Processing**
3. **Evidence-Preserving Incident Correlation**

### Non-Negotiable Integrity Rules
- **No fabricated results:** Every metric reported in future sessions must come from a real, logged, reproducible run on the student's Windows 11 machine (with exact transcripts and raw per-session files preserved).
- **No predetermined conclusions:** Hypotheses are framed neutrally. Null, mixed, or unfavorable outcomes (including cases where a tuned fixed rule equals or outperforms a personalized rule) must be reported with exact absolute differences.
- **No unverified external citations:** This document introduces no external bibliographic citations. Standard mathematical definitions are written out explicitly.
- **Urgent delivery is an invariant, never a learned score:** Forced display of urgent source warnings (`urgent = true`) is tested and reported separately from anomaly detection metrics so forced alerts never inflate Precision or Recall.
- **Pre-grouping vs. post-grouping separation:** Detection quality (Precision, Recall, F1, false alerts per benign hour) is always measured **before** incident grouping so alert deduplication cannot masquerade as improved detection accuracy.
- **Synthetic and bounded data only:** Evaluation uses synthetic replay scenarios (and, only if later approved, opt-in dummy-file practice-folder counts). No personal files, private logs, or malware samples are used, and results do **not** claim malware detection accuracy.

---

## 2. Shared Experimental Governance and Dataset Partitioning

To prevent data leakage and overfitting, all experiments follow a strict three-tier data separation (to be specified in full in `docs/DATASET_SPEC.md`):

| Partition | Purpose | Allowed Operations |
|---|---|---|
| **1. Reference Demonstration Fixture** | Regression compatibility with Milestone 0 (`cicada.py` 4-event fixture) | Verify exact backward compatibility only; **never** used to claim research efficacy. |
| **2. Development Sessions (Seeded Synthetic)** | Parameter selection (e.g., tuned fixed cutoff, history length $n \in \{10, 30, 60\}$, median multiplier $k$, MAD multiplier $c$, grouping window trade-offs) | Exploratory tuning, bug fixes, and selecting a single frozen configuration per comparator. |
| **3. Holdout Evaluation Sessions (Untouched)** | Final confirmatory reporting | **Read-only.** Executed **after** freezing code, parameters, recall tolerance, and baseline lifecycle rules. Never used to re-tune parameters. |

### Ground-Truth Labelling Rules
- Ground-truth expectations are authored in a **prewritten scenario sheet** stored in a separate scoring file (outside the event payload) containing: `session_id`, `expected_attention_interval`, `incident_group_id` (independent ground-truth incident identifier), `source_type`, `context_id`, `is_urgent_source`, and `rationale`.
- Ground-truth labels are **never** passed into policy, scoring, baseline, or grouping functions.
- Expected labels cover diverse conditions: quiet vs. active contexts, benign bursts, scripted anomalies, unseen contexts, zero-median histories, gradual drift, timestamp gaps, repeated alerts, unrelated nearby incidents, and urgent escalation boundaries (e.g., ordinary → urgent → ordinary within the same window).

### Baseline Lifecycle Rules (Contribution 1 & Shared Pipeline)
1. **Learning state:** Each `(source_type, context_id, metric)` starts in explicit `learning` mode using a documented fallback rule until it accumulates $n$ eligible historical windows.
2. **Eligibility:** Only **earlier, complete, normal observations** explicitly approved by the student (or scripted benign approval in replay) may enter the baseline. Urgent, uncertain, anomalous, and missing records are excluded.
3. **Immutable snapshot:** Activating a baseline creates an immutable versioned snapshot (storing the latest $n$ eligible windows). Resetting creates a new snapshot version while retaining prior snapshots for auditability.
4. **Evaluation freeze:** During every evaluation session, baseline updates are **frozen** so future or test-time observations never leak backward into training windows.

### Mandatory Reproducibility Metadata
Every logged experimental run must save a machine-readable manifest containing:
- `run_id`, `timestamp_utc`, `code_revision` (Git commit hash once Git is initialized)
- `dataset_version`, `partition` (`dev` or `holdout`), `session_id`, `random_seed`
- `baseline_snapshot_id`, `policy_name`, `policy_parameters` (including cutoffs, $n$, $k$, $c$, window $W$)
- `pre_registered_recall_tolerance` (recorded before holdout execution)
- `hardware_and_runtime` (Windows build, CPU model, usable RAM, Python exact version—currently `3.13.13` in `.venv` vs. `3.12` target—and optional model identifier or `"none"`).

---

## 3. Contribution 1 — Personalized Behavioural Anomaly Detection

### 3.1 Research Question
On single-PC synthetic behavioural event streams spanning both quiet and high-volume contexts, how do personalized per-context historical baselines (median-based and MAD-based) compare with fixed global thresholds in balancing anomaly recall, precision, and false alerts per benign hour—measured strictly before incident grouping and separately from forced urgent warnings?

### 3.2 Hypotheses
- **Null Hypothesis ($H_{0,1}$):** Across unseen holdout sessions covering heterogeneous contexts, personalized per-context baselines (median threshold and MAD threshold) show **no difference** in pre-grouping false alerts per benign hour, precision, recall, or F1 score compared with a fixed global threshold (both starter reference and development-tuned).
- **Alternative Hypothesis ($H_{1,1}$):** Across unseen holdout sessions covering heterogeneous contexts, personalized per-context baselines produce a **measurable difference** (which may be favorable, unfavorable, or trade-off-dependent) in pre-grouping false alerts per benign hour, precision, recall, or F1 score relative to fixed global thresholds, evaluated against a pre-registered recall tolerance.

### 3.3 Variables
- **Independent Variables:**
  - Detection algorithm family:
    - **A. Fixed global threshold** (both Milestone 0 reference $T_{\text{fixed}} = 15$ and a development-tuned fixed threshold $T_{\text{fixed}}^*$).
    - **B. Personalized median threshold** ($T_{\text{med}}(c) = k \cdot \max(1, \tilde{x}_c)$, with $k$ selected on development sessions; starter provisional value $k = 3$).
    - **C. Personalized Median Absolute Deviation (MAD) threshold** where appropriate ($T_{\text{mad}}(c) = \tilde{x}_c + \gamma \cdot \max(\epsilon, \text{MAD}_c)$ or scaled $\tilde{x}_c + \gamma \cdot \max(\epsilon, 1.4826 \cdot \text{MAD}_c)$, with $\gamma$ and floor $\epsilon > 0$ fixed on development sessions).
    - **D. (Deferred Later Comparison) Isolation Forest** — only if sufficient varied multivariate/longitudinal data, fixed random seeds, approved dependencies, and project time support a fair comparison.
  - Provisional baseline hyperparameters tuned **only on development sessions**: history length $n \in \{10, 30, 60\}$ approved windows, multiplier $k$, and MAD parameter $\gamma$.
  - Context profile (quiet context, active context, unseen context, zero-median context, benign burst, gradual drift).
- **Dependent Variables:**
  - Pre-grouping Precision, Recall, F1 score (computed on eligible non-urgent events/intervals).
  - Pre-grouping False Alerts per Benign Hour ($\text{FABH}_{\text{pre}}$).
  - Urgent Delivery Rate / Missed Urgent Events (tracked separately as an invariant).
  - Cold-start / learning-state coverage (fraction of events evaluated under fallback while `< n` approved samples exist).
- **Controlled Variables:**
  - Identical validated input event stream and chronological order across all comparators.
  - Identical ground-truth label file, hidden from all detectors.
  - Identical training/development/holdout partition boundaries and frozen baseline snapshots.
  - Grouping disabled during primary detection scoring (so grouping does not confound detection metrics).
  - Urgent warning bypass rule held identical across all comparators (and excluded from learned detection counts).

### 3.4 Comparator Algorithms

| ID | Comparator | Formula / Rule | Edge-Case Behaviour | Phase & Status |
|---|---|---|---|---|
| **1A** | **Fixed Global Threshold** | Trigger if $x_t \ge T_{\text{fixed}}$ (evaluated at both starter reference $T_{\text{fixed}} = 15$ and development-tuned $T_{\text{fixed}}^*$). | Same cutoff applies to all contexts, including unseen contexts. | Primary baseline (`[PLANNED]` in evaluator) |
| **1B** | **Personalized Median Threshold** | If context has $\ge n$ approved samples: $T_{\text{med}}(c) = k \cdot \max(1, \tilde{x}_c)$, trigger if $x_t \ge T_{\text{med}}(c)$. Otherwise apply documented learning-mode fallback. | $\max(1, \tilde{x}_c)$ prevents a zero threshold when $\tilde{x}_c = 0$; unseen contexts use explicit learning fallback. | Primary personalized method (`[PLANNED]`) |
| **1C** | **Personalized MAD Threshold** | Where dispersion is meaningful ($\ge n$ approved samples): $\text{MAD}_c = \text{median}(|x_i - \tilde{x}_c|)$; $T_{\text{mad}}(c) = \tilde{x}_c + \gamma \cdot \max(\epsilon, s \cdot \text{MAD}_c)$ where $s \in \{1.0, 1.4826\}$ and $\epsilon > 0$ are fixed on dev sessions. | When $\text{MAD}_c = 0$ (e.g., constant or mostly-zero history), raw MAD collapses to zero; the floor $\epsilon$ (or explicit fallback to Rule 1B) prevents triggering on every nonzero value. | Secondary robust comparator (`[PLANNED]`) |
| **1D** | **Isolation Forest (Later Extension)** | Unsupervised tree-isolation anomaly score fit strictly on earlier approved windows with fixed random seed and dev-selected score cutoff. | **Not included in initial Week 3–6 evaluation.** Activated only if data volume, feature richness (beyond a single scalar count), approved library installation, and schedule allow a fair, non-trivial comparison. | Deferred later comparison (`[PLANNED — CONDITIONAL]`) |

### 3.5 Experimental Methodology
1. Freeze the synthetic dataset specification (`docs/DATASET_SPEC.md`) with separated development and holdout sessions and independent ground-truth files.
2. Verify all sessions pass the strict Milestone 1 batch validator before any policy runs.
3. On **development sessions only**:
   - Evaluate candidate settings for $T_{\text{fixed}}^*$, history length $n \in \{10, 30, 60\}$, median multiplier $k$, and MAD parameters $(\gamma, \epsilon, s)$.
   - Select one configuration per comparator and pre-register a minimum acceptable recall tolerance (e.g., maximum allowable recall drop relative to $T_{\text{fixed}}^*$).
4. Freeze all code, snapshots, and parameters; record commit hash and manifest.
5. Run all comparators (1A reference, 1A tuned, 1B, and 1C) on **untouched holdout sessions** with grouping disabled and baseline updates frozen.
6. Compute per-session and aggregate metrics (Section 6), separately logging urgent delivery invariants and learning-state fallback counts.
7. Report exact raw confusion counts ($TP, FP, FN, TN$) and absolute metric differences between comparators, even if unfavorable.

### 3.6 Evaluation Metrics
- Pre-grouping Precision, Recall, F1 score (eligible non-urgent events/intervals).
- Pre-grouping False Alerts per Benign Hour ($\text{FABH}_{\text{pre}}$).
- Urgent Delivery Rate and Missed Urgent Count (separate invariant).
- Fallback / learning-state rate and missing-data count.

### 3.7 Potential Biases
- **Scenario construction bias:** Because synthetic scenarios are authored for the project, choosing quiet vs. busy magnitudes that artificially match $k=3$ could favor Rule 1B over Rule 1A. *Mitigation:* include a development-tuned fixed comparator $T_{\text{fixed}}^*$, include adversarial benign bursts and gradual drift, and keep holdout sessions untouched during tuning.
- **Urgent-flag inflation bias:** Counting forced `urgent = true` alerts as true positives would artificially inflate Recall and Precision for every detector. *Mitigation:* exclude forced urgent alerts from learned Precision/Recall and report urgent delivery separately.
- **Deduplication masking bias:** Measuring false alerts only after grouping makes noisy detectors look better than they are. *Mitigation:* always report pre-grouping detection metrics first.
- **Single-scalar ceiling:** Single-feature counts may not differentiate Isolation Forest from simple univariate quantiles. *Mitigation:* defer Isolation Forest until richer multi-feature data exists.

### 3.8 Failure Conditions
The experiment for Contribution 1 is marked **failed / invalid** if any of the following occur:
- Any ground-truth label is read by, or derived from, a detector or baseline function.
- Baseline updates occur during holdout evaluation (leakage).
- Any urgent source warning is dropped or suppressed by a threshold rule (`Missed Urgent > 0`).
- Zero-median or unseen-context inputs raise unhandled exceptions or produce `NaN`/negative thresholds.
- Holdout sessions are re-run after re-tuning parameters without disclosing a new unseen test set.

### 3.9 Limitations
- Synthetic single-PC event counts cannot prove real-world malware detection accuracy.
- A file-count-change metric (Milestone 4) misses in-place file edits, renames, and balanced create/delete pairs within the same polling interval.
- Constant or zero-inflated histories yield $\text{MAD}_c = 0$, making MAD sensitive to the choice of floor $\epsilon$.
- Gradual adversarial drift ("slow boiling") could slowly shift future approved baselines if anomalous periods were mistakenly approved by a user.

---

## 4. Contribution 2 — Resource-Adaptive Processing

### 4.1 Research Question
On a single consumer Windows 11 laptop running normal background workloads, how do deterministic templates, continuous optional local model inference (if available), and resource-adaptive local inference (if available) compare in notification latency, CPU consumption, peak memory usage, and graceful fallback reliability—without ever delaying or suppressing core deterministic security alerts?

### 4.2 Hypotheses
- **Null Hypothesis ($H_{0,2}$):** Under identical event streams and host conditions, resource-adaptive local inference shows **no difference** in CPU consumption, peak memory usage, or notification latency compared with continuous local inference (when a local model is available) or deterministic templates.
- **Alternative Hypothesis ($H_{1,2}$):** Under constrained or fluctuating host resources, resource-adaptive local inference produces a **measurable difference** in CPU consumption, peak memory usage, or notification latency relative to continuous local inference while preserving deterministic template delivery and zero missed urgent alerts.

### 4.3 Critical Separation: Simulated Scheduling vs. Actual Hardware Measurements

To preserve scientific honesty, Contribution 2 is divided into **two strictly separated experimental tracks** that must **never** be mixed in the same table or chart:

| Track | What It Tests | Data / Instrumentation | What It Can and Cannot Claim |
|---|---|---|---|
| **Track 2-Sim: Simulated Resource Scheduling** | Correctness of scheduling logic, RAM/CPU threshold gates, pause handling, timeout enforcement, and template fallback transitions. | Mocked OS resource snapshots (e.g., abundant RAM, tight RAM `< 1 GiB`, high CPU, unavailable sensor, simulated slow model timeout). | **Can claim:** deterministic state-machine correctness and safe fallback behavior. **Cannot claim:** real Windows CPU savings, real RAM usage, or real model speed. |
| **Track 2-HW: Actual Hardware Performance Measurement** | Real runtime resource cost on this specific Windows 11 laptop (AMD Ryzen AI 7 350, ~13.77 GiB usable RAM, integrated Radeon 860M). | Real process CPU time, real peak working-set / RSS memory, and real wall-clock latency measured via OS/Python timers on deterministic templates, routing, and—**only if a local model is genuinely installed and runnable on this PC**—actual local inference. | **Can claim:** empirical single-PC performance under documented host load. **Cannot claim:** results for uninstalled models or generalization to other hardware. |

> **Unavailability Rule (from `ARCHITECTURE_REVIEW_01.md`):** If no local language model is installed or runnable within safe memory limits on this PC, Track 2-HW **must** measure and report Comparator 2A (deterministic templates and core routing) honestly, mark Comparators 2B and 2C hardware metrics as **`UNAVAILABLE (no local model installed)`**, keep Track 2-Sim clearly labeled as **simulated scheduler verification only**, and obtain written **Guide approval** before substituting or narrowing the agreed contribution.

### 4.4 Variables
- **Independent Variables:**
  - Explanation / processing policy:
    - **A. Deterministic templates** (always-on baseline; zero model calls).
    - **B. Optional continuous local inference** (if available: invokes local model for every generated notification card regardless of host headroom).
    - **C. Resource-adaptive local inference** (if available: invokes local model only when RAM/CPU/busy/pause budgets pass and enforces strict wall-clock timeout, otherwise falls back immediately to deterministic templates).
  - Resource condition:
    - In **Track 2-Sim:** scripted resource envelopes (`abundant`, `moderate`, `constrained_ram`, `high_cpu`, `sensor_unavailable`, `user_busy`, `paused`).
    - In **Track 2-HW:** documented host state (e.g., idle baseline vs. documented concurrent workload, logged via pre-run free RAM and CPU snapshot).
  - Event burst rate / session length.
- **Dependent Variables:**
  - Notification latency: time to first visible deterministic notice ($L_{\text{first}}$) and total explanation completion latency ($L_{\text{total}}$), reported as median ($p_{50}$), 95th percentile ($p_{95}$), and maximum in milliseconds.
  - Process CPU consumption (process CPU seconds $C_{\text{cpu}}$ and mean CPU utilization %).
  - Peak memory usage (peak process working set / RSS $M_{\text{peak}}$ in MiB; peak Python heap via `tracemalloc` reported separately).
  - Fallback / skip rate, timeout count, and urgent notice delivery latency.
- **Controlled Variables:**
  - Identical validated event stream, incident cards, and redacted numeric payloads across all comparators.
  - Identical hardware, Windows build, Python runtime, and power/plug-in state during Track 2-HW paired runs.
  - Identical timeout cap and strict prohibition on tool calls or non-redacted payloads.
  - Application coordinator owns fallback so template renderer and optional adapter remain independent.

### 4.5 Comparator Algorithms

| ID | Comparator | Behaviour | Availability Requirement |
|---|---|---|---|
| **2A** | **Deterministic Templates** | Formats every incident directly from immutable evidence facts (IDs, counts, thresholds, urgent flag). Never calls a model. | Always available (`[IMPLEMENTED]` minimal version in `cicada.py`; structured version `[PLANNED]`). |
| **2B** | **Optional Continuous Local Inference** | Calls the local model adapter on redacted numeric facts for every notification card (still subject to hard safety timeout so the app cannot hang forever). | Available **only if** an approved local model runs on this PC; otherwise marked `UNAVAILABLE` in Track 2-HW. |
| **2C** | **Resource-Adaptive Local Inference** | Checks RAM/CPU/busy/pause budget before calling the local model. Immediately serves deterministic template first; only augments with local model if budget permits and completes within strict timeout. | Scheduler logic testable in Track 2-Sim; hardware inference comparison requires an actual local model in Track 2-HW. |

### 4.6 Experimental Methodology
1. **Track 2-Sim (Unit & Replay Simulation):**
   - Feed identical synthetic incident batches through Comparators 2A, 2B (mocked local inference with controlled synthetic delay), and 2C under each scripted resource envelope.
   - Verify deterministic template delivery never fails, urgent notices are never blocked, timeouts always fall back cleanly, and zero non-redacted fields cross the adapter boundary.
2. **Track 2-HW (Actual Windows 11 Hardware Measurement):**
   - Record pre-run host state (plugged-in/battery status, free physical RAM, background load note, Python version).
   - Run warm-up discard (clearly documented) followed by $R \ge 5$ repeated paired trials per available comparator on the identical replay session (interleaving comparator order across trials to reduce thermal/OS drift).
   - Measure `time.perf_counter()` wall-clock latency, `time.process_time()` CPU seconds, and OS process peak memory (Windows `GetProcessMemoryInfo` / PeakWorkingSetSize, plus `tracemalloc` peak for Python objects). If a separate local model runtime process is used, measure **both** Python app process and model runtime process memory/CPU explicitly, or mark combined metrics `UNAVAILABLE` if child-process accounting is not instrumented.
   - Never compare simulated delays from Track 2-Sim against hardware timings from Track 2-HW.

### 4.7 Evaluation Metrics
- Notification latency ($L_{\text{first}}$, $L_{\text{total}}$: $p_{50}$, $p_{95}$, max in ms).
- CPU consumption (CPU seconds and mean CPU %).
- Peak memory usage ($M_{\text{peak}}$ in MiB).
- Fallback rate, timeout count, urgent delivery rate, and missing/unavailable measurement count.

### 4.8 Potential Biases
- **Background OS noise:** Windows Update, Defender scans, or open browser tabs can skew CPU and RAM measurements between runs (as already seen during initial inspection when live free RAM was ~370 MiB). *Mitigation:* close unnecessary apps, record pre-run free RAM, run multiple interleaved trials, and report median + IQR/min-max rather than a single run.
- **Cold-cache vs. warm-cache bias:** Model loading or SQLite page caching makes the first run slower. *Mitigation:* separate startup/model-load time from steady-state per-notification latency.
- **Unaccounted external process cost:** Measuring only the Python process while an external local model server consumes 4 GiB RAM would severely understate memory cost. *Mitigation:* explicitly track external runtime processes or flag total system memory as unavailable.

### 4.9 Failure Conditions
- Any urgent notification is delayed behind a blocking model call or dropped on model failure/timeout.
- Non-redacted personal data or raw file paths are sent to the optional model adapter (verified with synthetic marker strings).
- Simulated Track 2-Sim outputs are reported as real hardware benchmarks.
- Model metrics are fabricated or filled with `0` when no local model is installed (instead of `"UNAVAILABLE"`).

### 4.10 Limitations
- Hardware measurements apply strictly to one Windows 11 laptop and cannot be generalized across different CPUs, RAM sizes, or discrete GPUs.
- If no local model fits safely within available RAM on this PC, empirical comparison of 2B vs. 2C on real inference cannot be completed without Guide-approved hardware or scope adjustment.
- Template explanations are deterministic and accurate but less varied in phrasing than natural language models.

---

## 5. Contribution 3 — Evidence-Preserving Incident Correlation

### 5.1 Research Question
When processing chronological multi-event security streams containing repeated alerts, unrelated nearby incidents, and urgent escalations, how do grouping windows of 0 (no grouping), 1, 5, and 10 minutes affect notification reduction, incorrect incident merges, evidence retention (including per-event magnitudes and IDs), and urgent escalation visibility?

### 5.2 Hypotheses
- **Null Hypothesis ($H_{0,3}$):** Across unseen holdout sessions, grouping windows of 1, 5, and 10 minutes produce **no difference** in notification count, incorrect incident merges, or evidence retention compared with no grouping (0 minutes).
- **Alternative Hypothesis ($H_{1,3}$):** Increasing the grouping window across 0, 1, 5, and 10 minutes creates a **measurable trade-off** between notification reduction and the risk of incorrect incident merges across unrelated nearby events, while evidence-preserving SQLite linking maintains 100% evidence retention and zero merged urgent escalations.

### 5.3 Variables
- **Independent Variables:**
  - Correlation window policy (anchored at the first event of an open incident, matching identical `(source_type, context_id, metric, is_urgent=False)`):
    - **A. No grouping** (every triggered event emits a separate incident card).
    - **B. One-minute grouping** (window $W = 1$ minute; see Section 8 assumption regarding integer-minute vs. second-resolution timestamps).
    - **C. Five-minute grouping** ($W = 5$ minutes; $0 \le t - t_{\text{start}} < 5$, matching Milestone 0).
    - **D. Ten-minute grouping** ($W = 10$ minutes; $0 \le t - t_{\text{start}} < 10$).
  - Scenario stress patterns: repeated same-incident bursts, escalating magnitudes (e.g., count `6` followed by `99`), unrelated nearby incidents for the same context, exact boundary spacing ($t - t_{\text{start}} = W - 1$ vs. $W$), and ordinary → urgent → ordinary escalation sequences.
- **Dependent Variables:**
  - Notification reduction ($\text{NR}$, %).
  - Incorrect incident merges (count and rate of ground-truth-distinct incidents erroneously combined into one card, plus any urgent-boundary violation).
  - Evidence retention ($\text{ER}$, % of triggered raw event IDs, timestamps, and magnitudes recoverable from storage/card details, including across restart).
  - Notifications per ground-truth labelled incident (alert-to-incident ratio).
  - Post-grouping false cards per benign hour ($\text{FABH}_{\text{post}}$, always reported alongside $\text{FABH}_{\text{pre}}$).
  - Correlation runtime latency (benchmarking reverse-search vs. indexed lookup before optimizing, per `ARCHITECTURE_REVIEW_01.md`).
- **Controlled Variables:**
  - Identical upstream decision stream (same detector outputs fed to all four grouping policies).
  - Identical session boundaries (grouping state strictly reset between sessions).
  - Identical correlation key `(source_type, context_id, metric, severity)`.
  - Hard urgent-isolation invariant: urgent warnings are never merged into non-urgent cards, and an urgent event terminates/splits any surrounding ordinary sequence (e.g., ordinary at $t=0$, urgent at $t=1$, ordinary at $t=2$ yields 3 cards).
  - Evidence storage contract: every grouped card stores first, peak, and latest counts with timestamps and links all contributing `event_id`s in `incident_event`.

### 5.4 Comparator Algorithms

| ID | Comparator | Grouping Rule (Non-Urgent, Same Source/Context/Metric) | Expected Trade-Off to Measure |
|---|---|---|---|
| **3A** | **No Grouping** | Every triggered decision creates its own standalone card. | Baseline for zero incorrect merges and 0% notification reduction; maximum duplicate cards. |
| **3B** | **1-Minute Grouping** | Merge into open incident if $0 \le t - t_{\text{start}} < 1\text{ min}$ (requires sub-minute timestamps or explicit integer-minute convention; see Section 8). | Minimal merge risk; tests whether tight bursts consolidate without combining distinct episodes. |
| **3C** | **5-Minute Grouping** | Merge into open incident if $0 \le t - t_{\text{start}} < 5\text{ min}$ (Milestone 0 anchor rule). | Moderate consolidation; evaluates Starter default against shorter and longer windows. |
| **3D** | **10-Minute Grouping** | Merge into open incident if $0 \le t - t_{\text{start}} < 10\text{ min}$. | Potentially higher notification reduction, but higher risk of incorrectly merging distinct nearby incidents. |

### 5.5 Experimental Methodology
1. Freeze the upstream detector output for each development and holdout session so all four correlation policies (3A–3D) receive the exact same sequence of triggered decisions.
2. Execute 3A, 3B, 3C, and 3D independently on each session, resetting open-incident state cleanly between sessions.
3. Persist resulting `events`, `incidents`, and `incident_event` records to a fresh temporary SQLite database, close the connection, reopen it (restart test), and verify full evidence reconstruction (all `event_id`s, timestamps, and first/peak/latest counts).
4. Compare produced incident cards against the independent ground-truth `incident_group_id` column in the separate scoring file to count:
   - Notification reduction vs. 3A (No Grouping).
   - Incorrect incident merges (any card containing events belonging to $\ge 2$ distinct ground-truth incidents, or combining benign false alerts with a true incident, or violating an urgent boundary).
   - Duplicate cards (extra cards emitted for the same ground-truth incident).
   - Evidence retention across every triggered event.
5. Separately verify the two reproducible boundary probes from `ARCHITECTURE_REVIEW_01.md`:
   - Magnitude preservation probe: `count=6` then `count=99` within window must preserve `first=6, peak=99, latest=99` and both IDs.
   - Escalation boundary probe: ordinary (`t=0`), urgent (`t=1`), ordinary (`t=2`) must emit 3 cards.

### 5.6 Evaluation Metrics
- Notification reduction ($\text{NR}$).
- Incorrect incident merges (count and merge error rate $\text{IMR}$).
- Evidence retention ($\text{ER}$).
- Duplicate cards and notifications per labelled incident.
- Urgent isolation / missed urgent count (separate invariant).
- Pre-grouping vs. post-grouping false alerts per benign hour.
- Correlation runtime / notification latency.

### 5.7 Potential Biases
- **Artificial burst spacing bias:** Designing synthetic sessions where all true repeats are 2 minutes apart and all distinct incidents are 7 minutes apart would artificially favor the 5-minute window. *Mitigation:* include varied inter-arrival gaps spanning seconds, 1–4 minutes, 5–9 minutes, and $> 10$ minutes in the scenario sheet.
- **Hidden severity/magnitude loss:** Counting only ID retention without checking whether peak magnitude (`99` vs. `6`) is surfaced could hide evidence loss in the UI. *Mitigation:* define Evidence Retention to require both ID linkage and magnitude/timestamp recoverability.
- **Cross-session carryover:** Failing to reset grouping state between sessions could falsely merge events across unrelated test runs. *Mitigation:* enforce session reset as a hard invariant.

### 5.8 Failure Conditions
- Evidence retention falls below 100% (any triggered `event_id`, timestamp, or peak magnitude is lost or fails to survive SQLite restart).
- Any urgent warning is merged into a non-urgent incident or suppressed (`Missed Urgent > 0` or urgent escalation boundary violated).
- Events from different `source_type` values (e.g., synthetic vs. practice folder vs. Defender) are merged together.
- Post-grouping card counts are presented without pre-grouping alert counts.

### 5.9 Limitations
- Fixed time-window anchoring (`t - t_start < W`) cannot distinguish two genuinely independent security incidents that happen to strike the same context within $W$ minutes without richer causal telemetry (e.g., process trees, which are out of semester scope).
- Under Milestone 0/1 integer-minute timestamps (`minute: 0, 1, 2, ...`), a strict half-open 1-minute window ($0 \le t - t_{\text{start}} < 1$) merges only equal-minute events ($t = t_{\text{start}}$). Meaningful 1-minute grouping over sequential events requires either sub-minute (second-level) timestamps or an explicit inclusive rule—flagged for student/Guide approval in Section 8.

---

## 6. Mathematical Definitions of Evaluation Metrics

All metrics below are computed per session and aggregated (both micro-averaged over pooled counts and macro-averaged across sessions, where defined). Let every reported ratio also display its raw numerator and denominator in the form `value (numerator / denominator)`.

### 6.1 Detection Quality Metrics (Pre-Grouping, Eligible Non-Urgent Events/Intervals)

Let:
- $TP$ = number of ground-truth positive (anomalous, non-urgent) events/intervals correctly flagged by the detector.
- $FP$ = number of ground-truth benign (normal, non-urgent) events/intervals incorrectly flagged by the detector.
- $FN$ = number of ground-truth positive (anomalous, non-urgent) events/intervals missed by the detector.
- $TN$ = number of ground-truth benign events/intervals correctly not flagged.

1. **Precision:**
   $$\text{Precision} = \frac{TP}{TP + FP}$$

2. **Recall:**
   $$\text{Recall} = \frac{TP}{TP + FN}$$

3. **F1 Score:**
   $$F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}} = \frac{2 \cdot TP}{2 \cdot TP + FP + FN}$$

4. **False Alerts per Benign Hour (FABH):**
   Let $H_{\text{benign}}$ be the total duration (in hours) of ground-truth benign observation windows in the evaluated session(s).
   - **Pre-grouping (Detection metric):**
     $$\text{FABH}_{\text{pre}} = \frac{FP_{\text{pre}}}{H_{\text{benign}}}$$
   - **Post-grouping (Reported alongside, never instead of $\text{FABH}_{\text{pre}}$):**
     $$\text{FABH}_{\text{post}} = \frac{FP_{\text{cards}}}{H_{\text{benign}}}$$
   where $FP_{\text{cards}}$ is the count of emitted incident cards containing only benign (false-positive) events.

5. **Urgent Delivery Invariant (Reported Separately from Learned Detection):**
   Let $U_{\text{total}}$ be the number of ground-truth urgent source events (`urgent = true`) and $U_{\text{delivered}}$ be the number displayed intact as standalone urgent notices:
   $$\text{Urgent Delivery Rate} = \frac{U_{\text{delivered}}}{U_{\text{total}}}, \qquad \text{Missed Urgent} = U_{\text{total}} - U_{\text{delivered}}$$

### 6.2 Incident Correlation and Evidence Metrics

Let $N_{\text{raw}}$ be the total number of triggered alert events emitted before grouping (equivalent to Policy 3A: No Grouping), and $N_{\text{cards}}$ be the total number of incident cards emitted after applying grouping policy $W$:

6. **Notification Reduction ($\text{NR}$):**
   $$\text{NR} = \frac{N_{\text{raw}} - N_{\text{cards}}}{N_{\text{raw}}} \times 100\%$$
   *(Note: $\text{NR} = 0\%$ for Policy 3A by definition. A negative value would indicate a bug creating more cards than raw alerts.)*

7. **Incorrect Incident Merges:**
   Let $M_{\text{multi}}$ be the number of emitted multi-event incident cards ($|E_j| \ge 2$) and $M_{\text{incorrect}}$ be the number of emitted cards whose linked events $E_j$ violate any merge integrity rule:
   - Events in $E_j$ map to $\ge 2$ distinct ground-truth `incident_group_id` values; OR
   - $E_j$ mixes a ground-truth benign event with a ground-truth anomalous event; OR
   - $E_j$ merges across an urgent event or across different `(source_type, context_id, metric)` tuples.

   Report both the raw count $M_{\text{incorrect}}$ and the **Incorrect Merge Rate ($\text{IMR}$)**:
   $$\text{IMR} = \frac{M_{\text{incorrect}}}{N_{\text{cards}}} \times 100\%$$
   *(Also optionally report $M_{\text{incorrect}} / M_{\text{multi}} \times 100\%$ for merged-only cards, with both numerator and denominator shown.)*

   **Duplicate Cards (from `NEXT.md` Task 8):** For each ground-truth positive incident $g$ that receives $c_g \ge 1$ separate cards:
   $$\text{Duplicate Cards} = \sum_{g:\, c_g \ge 1} (c_g - 1)$$

8. **Evidence Retention ($\text{ER}$):**
   Let $E_{\text{triggered}}$ be the set of all raw events that triggered an alert (urgent or non-urgent), and let $E_{\text{recoverable}}$ be the subset of $E_{\text{triggered}}$ whose exact `event_id`, `timestamp`, `activity_count` (including correct card-level `first`, `peak`, and `latest` summary consistency), and `incident_id` link are faithfully recovered after SQLite persistence and restart:
   $$\text{ER} = \frac{|E_{\text{recoverable}}|}{|E_{\text{triggered}}|} \times 100\%$$
   *(Target invariant: $\text{ER} = 100\%$.)*

### 6.3 Resource and Latency Metrics (Track 2-HW Real Hardware Only)

For each trial $r \in \{1, \dots, R\}$ over wall-clock duration $\Delta t_{\text{wall}, r} > 0$:

9. **CPU Consumption:**
   - **Process CPU Seconds:**
     $$C_{\text{cpu}, r} = t_{\text{proc, end}, r} - t_{\text{proc, start}, r} \quad (\text{seconds, via } \texttt{time.process\_time()})$$
   - **Mean Process CPU Utilization (% of one logical core, normalized or raw as labeled):**
     $$U_{\text{cpu}, r} = \frac{C_{\text{cpu}, r}}{\Delta t_{\text{wall}, r}} \times 100\%$$
   *(Report median and min–max across $R$ trials; if an external local model process runs concurrently, report its CPU seconds separately and as a combined sum.)*

10. **Peak Memory Usage:**
    $$M_{\text{peak}, r} = \max_{t \in \text{trial } r} \text{WorkingSet}(t) \quad (\text{MiB, via Windows } \texttt{PeakWorkingSetSize})$$
    *(Report Python heap peak from `tracemalloc.get_traced_memory()[1]` separately in MiB; never conflate Python-only heap with OS Working Set or external model server RAM.)*

11. **Notification Latency:**
    For each alert event $i \in \{1, \dots, N_{\text{cards}}\}$:
    - **Time to First Visible Notice ($L_{\text{first}, i}$):**
      $$L_{\text{first}, i} = (t_{\text{template\_visible}, i} - t_{\text{event\_received}, i}) \times 1000 \quad (\text{ms})$$
    - **Total Explanation Latency ($L_{\text{total}, i}$):**
      $$L_{\text{total}, i} = (t_{\text{final\_explanation\_ready}, i} - t_{\text{event\_received}, i}) \times 1000 \quad (\text{ms})$$
    Summarize across events using median ($p_{50}$), 95th percentile ($p_{95}$), and maximum ($\max$), plus count of timeouts.

---

## 7. Handling Zero Denominators and Unavailable Measurements

### 7.1 Zero Denominator Policy
Division by zero is **never** silenced, converted to `0.0`, or coerced to `1.0` (for example, $0/0$ is **not** 100% precision or 100% recall). Every metric encountering a zero denominator must output **`N/A`** alongside its exact raw counts and reason:

| Metric | Zero-Denominator Condition | Required Output | Example Log Representation |
|---|---|---|---|
| **Precision** | $TP + FP = 0$ (no alerts triggered) | `N/A` | `N/A (0/0; no alerts emitted)` |
| **Recall** | $TP + FN = 0$ (benign-only session) | `N/A` | `N/A (0/0; no positive events)` |
| **F1 Score** | $\text{Precision}$ is `N/A`, $\text{Recall}$ is `N/A`, or $\text{Precision} + \text{Recall} = 0$ ($2TP + FP + FN = 0$ or $TP = 0$ with $FP + FN > 0$ gives $F_1 = 0.0$ when both Precision and Recall are defined!) | `N/A` if $TP + FP = 0$ or $TP + FN = 0$; `0.000` if $TP = 0$ while both $FP > 0$ and $FN > 0$ | `N/A (Precision or Recall undefined)` vs. `0.000 (0 / (0+FP+FN))` |
| **FABH** | $H_{\text{benign}} = 0$ (no benign time in session) | `N/A` | `N/A (FP / 0.0 h; no benign window)` |
| **Urgent Delivery Rate** | $U_{\text{total}} = 0$ (no urgent events in session) | `N/A` | `N/A (0/0; no urgent events)` |
| **Notification Reduction** | $N_{\text{raw}} = 0$ (no triggered alerts) | `N/A` | `N/A (0/0; no raw alerts)` |
| **Incorrect Merge Rate** | $N_{\text{cards}} = 0$ (or $M_{\text{multi}} = 0$ for merged-only rate) | `N/A` | `N/A (0/0; no cards emitted)` |
| **Evidence Retention** | $|E_{\text{triggered}}| = 0$ (no triggered events) | `N/A` | `N/A (0/0; no triggered events)` |
| **Mean CPU Utilization** | $\Delta t_{\text{wall}, r} = 0$ (timer resolution underflow) | `N/A` | `N/A (elapsed wall time 0.0 s)` |

- **Macro-averaging rule:** When computing macro-averages across multiple sessions, exclude `N/A` sessions from the mean and explicitly report the number of contributing sessions (e.g., `mean across 7/10 sessions; 3 N/A`).

### 7.2 Unavailable Measurements Policy
When a measurement genuinely cannot be obtained, record **`UNAVAILABLE`** with a structured reason code and increment `missing_data_count` in the run summary:

| Situation | Required Status | Prohibited Behaviour |
|---|---|---|
| No local language model installed (Comparators 2B, 2C in Track 2-HW) | `UNAVAILABLE (no_local_model_installed)` | Never substitute Track 2-Sim numbers or fabricate timings. |
| Insufficient data or unapproved ML package for Isolation Forest (Comparator 1D) | `UNAVAILABLE (deferred_insufficient_data_or_dependency)` | Never invent placeholder F1 scores. |
| Windows Defender read-only access blocked or service inactive (Milestone 6) | `UNAVAILABLE (os_access_denied_or_inactive)` | Never elevate privileges or fake "clean" status. |
| OS memory/CPU counter query fails | `UNAVAILABLE (sensor_query_failed)` | Never log `0 MiB` or `0.0 s`. |
| External model runtime process memory not instrumented | `UNAVAILABLE (external_process_unmeasured)` | Never report Python-only RSS as total model memory. |
| Missing or corrupted event records in a replay file | Batch rejected by Milestone 1 validator; logged in `missing_data_count` if evaluating incomplete scenario logs | Never silently drop missing timestamps or fill gaps with zeros. |

---

## 8. Threats to Validity

### 8.1 Internal Validity
- **Data Leakage & Retuning Bias:** Tuning $T_{\text{fixed}}^*$, $k$, $\gamma$, or $n$ on holdout sessions—or allowing baselines to update during evaluation—would invalidate comparisons. *Mitigation:* strict dev/holdout split, immutable baseline snapshots, frozen evaluation flag, and pre-registered recall tolerance.
- **Confounding Grouping with Detection:** Reporting post-grouping false cards without pre-grouping false alerts hides poor detectors behind aggressive merging. *Mitigation:* mandate separate pre-grouping and post-grouping metrics.
- **Urgent-Rule Confounding:** Counting forced urgent alerts in Recall/Precision masks true anomaly detection performance. *Mitigation:* isolate urgent delivery as a separate invariant.
- **Host Background Interference (Track 2-HW):** Windows background tasks, thermal throttling, or low free RAM (observed as low as ~370 MiB during initial inspection) can introduce variance into CPU, RAM, and latency trials. *Mitigation:* record pre-run host state, interleave comparator trials, run $R \ge 5$ repeats, and report distributions (median, $p_{95}$, min–max).
- **Environment Version Drift:** The project specifies Python 3.12 as target while the local `.venv` currently runs Python `3.13.13`. *Mitigation:* record the exact Python version in every run manifest and keep Python version constant across paired trials.

### 8.2 Construct Validity
- **Single-Metric Simplification:** Representing application or folder activity as a single nonnegative count misses in-place file edits, renames, simultaneous equal create/delete pairs, and multi-event semantic patterns. *Mitigation:* explicitly call the Milestone 4 metric "change in file count," keep it separate from application counts and PC workload metrics, and avoid claiming general intrusion or malware detection.
- **Ground-Truth Subjectivity:** Because synthetic scenarios and "expected attention" labels are written by the student, label definitions may reflect one author's assumptions about what counts as anomalous or as a distinct incident. *Mitigation:* document clear, objective scenario-labelling rules in `docs/DATASET_SPEC.md` and submit them for Guide review prior to holdout runs.
- **Timestamp Granularity for 1-Minute Grouping:** Integer-minute timestamps (`0, 1, 2, ...`) collapse a strict half-open 1-minute window ($[0, 1)$) into simultaneous same-minute events only, which may under-represent realistic 1-minute grouping behaviour. *Mitigation:* resolve timestamp resolution (integer minutes vs. seconds) before implementing Milestone 8 / Comparator 3B.
- **Proxy Metric for Resource Stress:** Simulated resource envelopes (Track 2-Sim) test scheduling correctness but do not capture real Windows memory paging, GPU memory sharing, or OS scheduler contention. *Mitigation:* strictly separate Track 2-Sim from Track 2-HW.

### 8.3 External Validity
- **Single-PC Limitation:** All runs occur on one Windows 11 laptop (AMD Ryzen AI 7 350, ~13.77 GiB usable RAM, integrated Radeon 860M). Results cannot be generalized to other operating systems, enterprise fleets, multi-user servers, or lower/higher-spec PCs.
- **Synthetic-to-Real Gap:** Synthetic event sequences and dummy-file practice folders do not capture the complexity, noise, or adversarial sophistication of real-world endpoints or actual malware.
- **No Live Malware Validation:** CICADA does not run against malware samples or live exploits; therefore no real-world security protection claim is made.

### 8.4 Conclusion Validity
- **Small Sample Size / High Variance:** Limited numbers of synthetic sessions or rare positive events can yield wide variance in Recall, F1, and `N/A` sessions. *Mitigation:* report exact raw counts $(TP, FP, FN, TN)$, per-session breakdowns, and micro + macro aggregates rather than cherry-picked averages; avoid claiming statistical significance unless sample size and appropriate non-parametric paired tests justify it.
- **Zero-MAD Sensitivity:** When historical windows are mostly constant or zero, MAD equals zero and Comparator 1C depends heavily on the chosen floor $\epsilon$. *Mitigation:* pre-register the zero-MAD fallback rule on development sessions and disclose how often $\text{MAD}_c = 0$ occurred.

---

## 9. Assumptions Requiring Student or Guide Approval

Before implementing the Milestone 1 reader, Milestone 8 replay evaluator, or `docs/DATASET_SPEC.md`, the following provisional assumptions require explicit **Student** and/or **Guide** confirmation:

1. **Resequencing Evaluation Before Full Infrastructure (`ARCHITECTURE_REVIEW_01.md`):** Confirm whether to build the validated reader (Week 2) and a minimal reproducible replay evaluator (Week 3) *before* SQLite, GUI, and collectors, rather than waiting until Milestone 8 in `NEXT.md`.
2. **Pre-Registered Recall Tolerance (Contribution 1):** Choose and lock the maximum acceptable Recall drop (relative to the tuned fixed comparator $T_{\text{fixed}}^*$) on development sessions before touching holdout sessions.
3. **Provisional Statistical Parameters (Contribution 1):** Confirm that starter constants ($T_{\text{fixed}} = 15$, multiplier $k = 3$, history length $n = 30$) are provisional only, that $n \in \{10, 30, 60\}$ and tuned $T_{\text{fixed}}^*$ may be evaluated on development sessions, and approve the exact **zero-MAD fallback rule** ($\epsilon$ floor vs. fallback to median rule) and MAD scale factor ($s = 1.0$ vs. $1.4826$).
4. **Isolation Forest Deferral Gate (Contribution 1D):** Confirm the explicit criteria (minimum session/sample count, feature dimensionality, approved package installation, and timeline) required before enabling Isolation Forest, or confirm leaving it as documented future work if single-scalar counts do not warrant it.
5. **Timestamp Resolution for 1-Minute Grouping (Contribution 3B):** Confirm whether replay datasets will support sub-minute (second-level) timestamps—so $0 \le t - t_{\text{start}} < 60\text{ s}$ meaningfully tests 1-minute grouping—or remain integer-minute (where $[0, 1)$ min merges only equal-minute events while $[0, 1]$ min merges adjacent minutes).
6. **Hardware Model Availability & Scope Fallback (Contribution 2 — Track 2-HW):** Confirm whether a small local language model will be approved and installed on this PC during the semester to measure Comparators 2B and 2C on real hardware, **or** obtain written Guide approval on how Contribution 2 will be scoped/evaluated (e.g., deterministic template + routing latency/memory + Track 2-Sim scheduler verification) if no local model is installed.
7. **Python Runtime Version:** Confirm whether to stay on the already-verified local **Python 3.13.13** `.venv` (documenting `3.13.13` in all run manifests) or install **Python 3.12** to match the target language specification in `PROJECT_CONTEXT.md`.
8. **Synthetic Dataset Scope & Session Count (`docs/DATASET_SPEC.md`):** Confirm the number and duration (benign hours, anomaly count, contexts) of development vs. holdout synthetic sessions needed to support credible university evaluation within the semester timeline.
9. **Opt-In Practice Folder Collector Scope:** Confirm whether the non-recursive dummy-file count collector (Milestone 4) will be included in the formal evaluation or kept strictly as a secondary system demonstration (given its documented blind spots on edits, renames, and balanced create/delete pairs).
10. **AI Assistance & Review Workflow:** Confirm compliance with the Guide's AI-use and prior-approval policy (one accountable student author reproducing all runs locally, maintaining the research diary in `dev_logs/`, and logging every AI tool used).
