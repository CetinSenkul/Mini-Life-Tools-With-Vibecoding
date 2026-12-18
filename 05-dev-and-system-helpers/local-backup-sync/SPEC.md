# Local Backup Sync — Specification

## 1. Problem & Goal
Incremental folder backup and local mirror utility with checksum verification.

## 2. Core Requirements (MVP)
- [ ] Sync modified and new files incrementally between local folders/drives
- [ ] Support ignore globs and `--dry-run` preview mode
- [ ] Verify copied files using SHA-256 checksums
- [ ] 100% local-first execution (no external cloud dependency)

## 3. Tech Stack & Prerequisites
- **Stack:** Python / CLI
- **Prerequisites:** Python 3.11+

## 4. Local Data & Storage
- **Format:** Local JSON manifest (stored outside Git tracking; see root `.gitignore`)
- **Config:** Use `config.example.json` for committed defaults and `config.json` for local user overrides.

## 5. Out of Scope (Non-Goals)
- Cloud sync or mandatory user accounts

## 6. Roadmap
- **v0.1.0:** Core MVP functionality
- **v0.2.0:** Polish, scheduling guide, and packaged release
