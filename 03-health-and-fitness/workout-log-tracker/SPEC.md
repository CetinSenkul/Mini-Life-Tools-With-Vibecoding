# Workout Log Tracker — Specification

## 1. Problem & Goal
Minimal local-first exercise log, progressive overload tracker, and workout history viewer.

## 2. Core Requirements (MVP)
- [ ] Log workout sessions with exercises, sets, reps, and weight
- [ ] View exercise history and personal records
- [ ] Export workout logs to CSV / JSON
- [ ] 100% local-first data storage (no external cloud dependency)

## 3. Tech Stack & Prerequisites
- **Stack:** Python / CLI
- **Prerequisites:** Python 3.11+

## 4. Local Data & Storage
- **Format:** SQLite / JSON (stored outside Git tracking; see root `.gitignore`)
- **Config:** Use `config.example.json` for committed defaults and `config.json` for local user overrides.

## 5. Out of Scope (Non-Goals)
- Cloud sync or mandatory user accounts

## 6. Roadmap
- **v0.1.0:** Core MVP functionality
- **v0.2.0:** Polish, export/import, and packaged release
