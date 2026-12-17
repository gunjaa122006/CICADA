# AI coding sessions
Give Antigravity the following common instruction followed by ONE numbered task.

Read README.md, cicada.py, test_cicada.py and NEXT.md. Explain your plan in plain language. Work only inside the project. Keep the original synthetic demo and tests intact. Never use administrator rights, execute user text, disable protection, upload data or access personal files. Ask before installation. Add focused tests, run all tests and report exact results, changed files, rollback instructions and one viva question. Explain any failure. Stop after the requested task.

1. Move a copy of the fixture to data/demo.json. Add a validated event reader in a new module. Reject negative counts, repeated IDs, out-of-order timestamps and unsupported fields. Match existing outputs exactly.
2. Add a separate SQLite store with events, incidents, incident_event links and feedback. Use synthetic records. Make repeated imports idempotent. Verify all evidence survives restart.
3. Add a Tkinter view with Replay, Fixed, Busy, Details and Pause. Use a permanent synthetic banner. Show grouped source IDs and the threshold calculation.
4. Add an opt-in read-only collector for counts of files in a user-selected empty practice directory populated with dummy files. Poll once a minute, store only absolute change in count and timestamp. No recursive traversal. Stop on pause. This metric misses edits and simultaneous additions and deletions. Keep its history separate from application events.
5. Add a new baseline per folder alias for that metric. Use only approved earlier windows. Show learning until 30 approved samples. Freeze training when evaluating. Test zero median and unseen contexts. Keep 3x as an experimental parameter.
6. Add read-only Windows Defender status and recent detection summaries via a fixed local interface. Handle unavailable access explicitly. Test using mocks. Keep simulated and live sources separate. Do not change settings.
7. Build a local intent router for status, explain, history and compare. Start with phrases and synonyms. Reject ambiguous requests. Add a separate compact classifier trained on student-written examples and evaluate against held-out paraphrases. Never pass text to a shell.
8. Add a reproducible replay evaluator for fixed versus personal and grouped versus ungrouped policies. Keep labels independent of model outputs. Save per-session metrics and missing data. Report missed urgent events and duplicate cards separately.
9. Add optional local explanation plugin disabled by default. Use redacted numeric facts only. Keep a template available, time out gracefully and prohibit tool calls. If no model is installed, clearly label model metrics unavailable.
