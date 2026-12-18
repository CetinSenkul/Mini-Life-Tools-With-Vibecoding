# Time Planner Desktop — Specification

## 1. Problem & Goal
Offline daily time-blocking and task planner with local SQLite persistence.

## 2. Core Requirements (MVP)
- [ ] Create, edit, and reorder daily time blocks
- [ ] Link tasks to time blocks and track completion status
- [ ] Built-in **English / Turkish (`EN` / `TR`)** UI language switcher (persisted in local user config)
- [ ] Single-file self-contained `.exe` builds targeting Windows 11 and Windows 10
- [ ] Export daily/weekly plans to Markdown or JSON
- [ ] 100% local-first data storage (no external cloud dependency)

## 3. Tech Stack & Prerequisites
- **Stack:** C# / WPF
- **Prerequisites:** .NET 8 SDK (Windows)

## 4. Local Data & Storage
- **Format:** SQLite / JSON (stored outside Git tracking; see root `.gitignore`)
- **Config:** Use `config.example.json` for committed defaults and `config.json` for local user overrides.

## 5. Out of Scope (Non-Goals)
- Cloud sync or mandatory user accounts

## 6. Roadmap
- **v0.1.0:** Core MVP functionality
- **v0.2.0:** Polish, export/import, and packaged release
