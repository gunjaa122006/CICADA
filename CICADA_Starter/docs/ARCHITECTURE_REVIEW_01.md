# CICADA | Architecture review 01

**18 December 2026 · v0.1.0 · Week 1, Task 6 · Technical recommendation**

**Decision — Preserve the working demonstration and proceed to a validated replay reader after recording the baseline.** The full 15-component design is a roadmap. The semester question is whether one Windows PC can give its user fewer irrelevant or repeated notices while keeping the evidence behind every warning accessible.

This is an AI-assisted engineering review. It does not certify academic approval, student authorship or production readiness. The student supplied the separate GPT review as Pasted text(2).txt. Its recommendations inform this independent follow-up. I independently examined the uploaded ARCHITECTURE.md, PROJECT_CONTEXT.md, cicada.py and test_cicada.py. Findings below apply to those snapshots. No source files were changed.

## 1. Verified starting point

I ran the uploaded Python files in the review workspace. All six tests passed. Repeat on the student's Windows environment and retain that separate transcript. The demonstration uses four chronological synthetic events and hardcoded histories. The median is computed at runtime from those histories. Nothing is learned or saved between executions.

| Command | Observed output | Meaning |
|---|---|---|
| review | editor B,C and urgent D | The editor threshold is 6 and the backup threshold is 30. |
| fixed | backup A and urgent D | A single threshold of 15 changes which application is flagged. |
| busy | editor B,C and urgent D, shorter text | The user selects a flag. CPU use is never sampled. |
| explain | Both medians, thresholds and the urgent rule | A fixed explanation describes this particular fixture. |

Both policies display two cards. Their relevance cannot be determined from this fixture. Neither policy identifies malware. Exact command matching demonstrates routing only.

## 2. Decisions and priorities

| Order | Finding | Required decision and evidence |
|---|---|---|
| P0 | review trusts every tuple. Duplicate IDs, negative values and out-of-order times can corrupt interpretation. | Put a strict reader before review. Reject the whole batch before returning any events. Preserve the original demo as the reference. |
| P0 | The four examples favor a particular story. The urgent flag forces display under both policies. | Label expected attention independently before scoring. Test urgent delivery as a separate invariant. Never count forced delivery as a learned detection. |
| P0 | Component 15 arrives too late to control selection bias. | Write the protocol in Week 2 and a small replay evaluator in Week 3. Reserve unseen sessions before tuning. |
| P1 | Grouped cards retain IDs but display only the first count. | Persist original events and link them to the incident. Display first, peak and latest counts with times and expandable IDs. |
| P1 | Components 11 and 12 describe each other as dependencies. | Make the application coordinator own the fallback. The template renderer and optional adapter each accept the same immutable facts. Neither imports the other. |
| P1 | Privacy promises have no enforcement in the demo. | Use a field allowlist, local-only storage, visible pause and deletion controls. Verify with synthetic marker strings and a restart test. |
| P1 | Folder totals cannot detect an edit, a rename or a balanced create/delete pair. | Call this metric change in file count. Keep folder metrics separate from per-app examples and PC workload metrics. |
| P2 | An LLM, classifier, new service and automatic remediation compete for time. | Keep exact commands and factual templates. Only add optional features after approval and core tests pass. |

### New reproducible observations

In the project root, run this in a Python interpreter with the original starter.

```python
from cicada import review
print(review([("a", 0, "editor", 6, False),
              ("b", 1, "editor", 99, False)]))
```

Observed one card with both IDs and the reason “Unusual count 6, threshold 6”. The second magnitude is absent. In the future grouped view, assert first = 6, peak = 99, latest = 99 and both IDs resolve to their original observations. Do not break baseline compatibility during the reader milestone.

A second probe used ordinary 9 at minute 0, urgent 0 at minute 1 and ordinary 9 at minute 2 for editor. The result was three cards. Adopt this escalation boundary explicitly and add a test so a future grouping change cannot silently merge across it.

## 3. Minimum architecture

```mermaid
flowchart TD
 A["Synthetic JSON or approved counters"] --> B["Validate full batch"]
 B --> C["Store original events"]
 C --> D["Compare fixed and personal rules"]
 C --> E["Preserve urgent source warning"]
 D --> F["Group events and link IDs"]
 E --> F
 F --> G["Show evidence and template immediately"]
 G --> H["Optional local paraphrase"]
 F --> I["Replay metrics"]
```

Keep one Python process and SQLite. Use separate pure functions for validation, scoring, grouping and rendering. A fixed command router calls approved functions. Text from a user, event or model never becomes a shell command. Urgent notices must remain visible even if storage, scoring or explanation fails. In a live implementation, display urgent source warnings immediately and report storage failure separately.

### Proposed data contract for Milestone 1

Use a JSON array of objects with exactly five fields. Map them to the existing tuple order. The following is a proposal for the new reader.

```json
[
  {"id":"A","minute":0,"app":"backup","count":18,"urgent":false},
  {"id":"B","minute":1,"app":"editor","count":9,"urgent":false},
  {"id":"C","minute":2,"app":"editor","count":9,"urgent":false},
  {"id":"D","minute":3,"app":"editor","count":0,"urgent":true}
]
```

- Require nonblank string identifiers and aliases. Reject surrounding whitespace, duplicate event IDs, missing or extra fields and malformed JSON.
- Use nonnegative integer minutes and counts. Reject booleans in numeric fields. Allow equal minutes in input order. Require an actual Boolean for urgent.
- Reject a non-array root. Define an empty array as valid with zero cards. On error return an indexed, field-specific message without echoing the full event.
- Compare loaded tuples with EVENTS. Compare review results for default, fixed and busy modes. Confirm the original six tests still pass. Add separate rejection tests including invalid last row and equal-minute acceptance.
- Do not add a database, live collector, model or UI in this change. Keep the fixture synthetic and tracked. Never stage private observations.

## 4. What six green tests actually cover

| Test | Current assertion | Additional check |
|---|---|---|
| test_groups | Personal mode yields B,C together and D alone. | Preserve every grouped magnitude. |
| test_fixed | Fixed mode yields A and D. | Test counts 14, 15 and 16. |
| test_boundary | Five minutes apart yields two cards. | Four minutes merges. Repeat at exact expiry. |
| test_busy | Urgent text survives and detail shortens. | Assert identical IDs and severity across modes. |
| test_unknown | One unseen app at 14 produces no card. | Check unseen app at 15 and history lengths 29 and 30. |
| test_invalid | An unsupported phrase returns help. | Check empty input and unsupported arguments. |

## 5. Research protocol

1. **Personalization.** Begin with fixed and median rules. Treat 15, multiplier 3 and 30 observations as provisional. Define the metric and interval before data collection. Fit only on earlier approved normal windows. Tune on separate development sessions. Freeze configuration and evaluate on later complete sessions. Add Isolation Forest only if enough varied data and time support a fair comparison.
2. **Grouping.** Compare the same event stream with grouping enabled and disabled. Link by source, alias, metric and severity. Anchor the five-minute interval at the first record. Check lost IDs, merged unrelated incidents, escalation visibility and notifications per labelled incident.
3. **Resource-aware explanations.** Start with templates. Measure time to first visible notice, CPU seconds and peak memory. Compare actual adaptive and always-on inference only if a local model runs on this PC. Otherwise report template and routing results, and obtain Guide approval for any substitution in the agreed contribution.
4. **Ground truth.** Use a prewritten scenario sheet with session ID, expected attention interval, rationale and source. Hide expected labels from the detector. Separate scripted anomalies from normal workloads. Recorded Windows event metadata can test source handling. It cannot supply missing app counts or establish malware accuracy.
5. **Report.** Record false alerts per benign hour, matched labelled incidents divided by eligible positives, and urgent delivery separately. Use N/A for zero denominators. Keep raw per-session results and document failures. Do not generalize from one computer.

## 6. Delivery sequence

| Timing | Exit evidence |
|---|---|
| Week 1, Tasks 7–14 | Windows test transcript, command outputs, student explanation, review, private Git snapshot, factual log and Guide status. |
| Week 2 | Confirm revised scope, schema, labels, metrics, permissions and acceptance tests. Implement validated reader first. |
| Week 3 | Build a reproducible replay evaluator and first policy comparison before database work. |
| Weeks 4–6 | Week 4 SQLite and restart tests. Week 5 approved history. Week 6 demonstrate the comparison in the CLI with preliminary timing and privacy evidence at Review 1. Deliver evidence one week before panel. |
| Weeks 7–9 | Refine grouping, dynamic explanations and a small Tkinter viewer. |
| Weeks 10–12 | Opt-in count-only collector if approved, scheduling measurements, frozen evaluation, clean setup and Guide review. |
| Weeks 13–14 | Freeze release, submit searchable report and demo, defend results and reconcile feedback. |

The context records Python 3.13.13 in the Windows virtual environment and 3.12 as the target. Record the version actually used. The starter alone gives no reason to reinstall. If relocating from Downloads, keep the original until a fresh environment in the destination passes the same tests. Recheck available memory before considering any model.

## 7. Week 1 exit decision

Proceed with the baseline walkthrough now, subject to the Guide's AI-use requirements. Keep one accountable student author. Antigravity implements bounded changes. A separate ChatGPT conversation reviews sanitized diffs and tests. The student reproduces results and explains the decisions. Obtain written endorsement for changes to approved scope. Pending items remain pending until verified.

Source record: uploaded project files listed above, CICADA Week 1 planners, the attached independent technical and academic review and independent execution in the review workspace. This document is a recommendation for the project folder. It does not modify ARCHITECTURE.md or the official plan.

## 8. Resolution of the supplied review

Adopt evaluation before infrastructure. Keep the academic deadlines in the supplied university guidance. In particular the Week 13 submission cannot depend on a Week 14 regression pass. This is a proposed resequencing for Guide review, not a silent amendment to the published planners.

### Week 1 documents to prepare before extending the code

- docs/RESEARCH_PROTOCOL.md — Define the primary comparison, a tuned fixed comparator and a historical median rule. Compare median absolute deviation as a robust alternative if time permits. Select settings on development sessions only. Record the recall tolerance before the holdout. Report absolute differences even when the direction is unfavorable.
- docs/DATASET_SPEC.md — Keep the original four events for demonstration, independent seeded sessions for development, and untouched sessions for final evaluation. Include quiet and active contexts, benign bursts, labelled anomalies, new contexts, zero history, drift, gaps, repeats, unrelated nearby incidents and urgent flags. Group sessions separately. Never pass labels into policy functions.
- Keep the five-field reader compatible with the starter. Store session ID and scenario metadata in an outer manifest, and ground truth in a separate scoring file. Reset grouping between sessions.

### Proposed baseline lifecycle

Start in learning mode with a documented fallback. Only the student may mark earlier, complete normal observations as eligible. Exclude urgent, uncertain and missing records. Compare development-only history lengths such as 10, 30 and 60. Use the latest selected number of eligible windows for each context. Store an immutable snapshot when activating a baseline. Reset by creating a new version and retaining the prior snapshot. Freeze updates during evaluation.

### Research integrity and performance

Measure false alerts before grouping as well as cards after grouping so deduplication cannot masquerade as better detection. Compare no grouping with 1, 5 and 10 minute windows. Record run ID, dataset version, session, baseline snapshot, code revision, policy parameters, seed, cutoff and environment. Benchmark the reverse search and repeated median calculation before optimizing. If needed, index open incidents by context and cache each frozen baseline.

Postpone a generative assistant, trained intent model, live Defender integration, background service and automatic system changes until the comparison works. Seek approval for any change to accepted deliverables. If Agentic AI remains the domain, demonstrate the bounded choice of analysis, evidence retrieval and explanation, and describe the exact commands honestly.
