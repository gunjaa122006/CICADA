# Changelog

All notable changes to **CICADA** (*Contextual Intelligence for Cybersecurity, Adaptive Detection and Autonomous Defence*) will be documented in this file.

The format follows a simplified [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) style, and this project uses semantic versioning (`MAJOR.MINOR.PATCH`).

## [0.1.0] - 2026-12-17

### Preserved
- Original Milestone 0 offline synthetic demo (`cicada.py`) and automated test suite (`test_cicada.py`).
- Original starter documentation (`README.md`, `NEXT.md`).
- Existing local Python virtual environment (`.venv`).

### Added
- `requirements.txt` documenting that no third-party packages are required yet (standard library only).
- `CHANGELOG.md` for tracking versioned project changes.
- `CONTRIBUTING.md` with project safety, privacy, testing, and research-diary guidelines.
- `docs/` directory for project documentation (with `docs/README.md`).
- `research/` directory for non-sensitive research documentation (with `research/README.md`).
- `dev_logs/` directory for development logs and research diary entries (with `dev_logs/README.md`).

### Changed
- Expanded `.gitignore` to exclude private datasets, databases, credentials/keys, environment files, virtual environments, Python caches, and OS temporary files while keeping all original rules.
