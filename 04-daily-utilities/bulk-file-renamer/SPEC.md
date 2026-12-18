# Bulk File Renamer — Specification

## 1. Problem & Goal
Fast batch file renaming utility with regex, numbering, and safe dry-run previews.

## 2. Core Requirements (MVP)
- [ ] Preview all rename operations in `--dry-run` mode before applying
- [ ] Support regex patterns, prefix/suffix, case normalization, and numbering
- [ ] Detect filename collisions and write a local undo manifest
- [ ] 100% local-first execution (no external cloud dependency)

## 3. Tech Stack & Prerequisites
- **Stack:** Python / CLI
- **Prerequisites:** Python 3.11+

## 4. Local Data & Storage
- **Format:** Local JSON undo log (stored outside Git tracking; see root `.gitignore`)
- **Config:** Use `config.example.json` for committed defaults and `config.json` for local user overrides.

## 5. Out of Scope (Non-Goals)
- Cloud sync or mandatory user accounts

## 6. Roadmap
- **v0.1.0:** Core MVP functionality
- **v0.2.0:** Polish, presets, and packaged release
