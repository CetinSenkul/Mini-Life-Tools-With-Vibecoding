# PDF Study Reader — Specification

## 1. Problem & Goal
Local-first desktop PDF reader with highlights, study notes, and markdown export.

## 2. Core Requirements (MVP)
- [ ] Open and navigate local PDF files smoothly
- [ ] Highlight passages and attach structured study notes
- [ ] Export highlights and notes to Markdown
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
