# Contributing to CICADA

**CICADA** — *Contextual Intelligence for Cybersecurity, Adaptive Detection and Autonomous Defence*  
**Version:** 0.1.0 | **Target Python:** 3.12 (Milestone 0 supports Python 3.11+) | **Platform:** Windows 11

CICADA is a local-first AI cybersecurity assistant developed as a university research project. Keep contributions small, transparent, and safe.

## Core Rules
- **One task at a time:** Make changes strictly for the current task.
- **Preserve working code:** Keep the original synthetic demo (`cicada.py`) and tests (`test_cicada.py`) intact unless explicitly updating them for a planned task.
- **Minimal dependencies:** Do not install unnecessary third-party packages (especially large ML libraries) unless required by the current task and approved first.
- **No administrator access:** Do not write code or commands that require elevated/administrator privileges.
- **Follow Guide approval:** Follow your research Guide's prior approval policy before major changes.

## Privacy and Safety
- Use **synthetic examples only** in code, tests, fixtures, docs, and logs.
- **Never** commit personal data, private datasets, real security logs, credentials, API keys, tokens, passwords, or `.env` files.
- **Never** execute text from user input (no shell execution or `eval`/`exec` on user strings).
- **Never** disable OS security protections or upload local files to external services.

## Local Setup and Running Tests
Activate or call the project virtual environment `.venv` and run the standard-library test suite from the project root:

```powershell
.\.venv\Scripts\python.exe -m unittest -v
```

*(If running outside `.venv`, `py -3 -m unittest -v` also works for Milestone 0.)*

## Recording Changes (Research Diary)
For every change, record an entry in `dev_logs/` (and update `CHANGELOG.md` for notable changes) with:
1. Date
2. Goal
3. Files created or modified
4. AI assistance used (if any)
5. Your own explanation of the change
6. Failed and passing tests
7. Git commit hash (once Git is initialized)
8. Remaining limitations
