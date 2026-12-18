# 🧰 Mini Life Tools With Vibecoding

> A personal, open-source monorepo of lightweight, **local-first** desktop & CLI tools for studying, time management, fitness tracking, and everyday productivity.

[🇹🇷 Türkçe](./README_TR.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Local-First](https://img.shields.io/badge/Data-100%25%20Local--First-brightgreen.svg)](#philosophy)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-orange.svg)](./CONTRIBUTING.md)

---

## 📦 Tool Catalog

**Status Legend:** `✅ Ready` · `🚧 In Progress` · `📝 Planned`

| Category | Tool | Description | Stack | Status |
| :--- | :--- | :--- | :--- | :---: |
| [Study & Learning](./01-study-and-learning/) | [PDF Study Reader](./01-study-and-learning/pdf-study-reader/) | Local-first desktop PDF reader with highlights, study notes, and markdown export. | C# / WPF | 📝 Planned |
| [Productivity & Time](./02-productivity-and-time/) | [Time Planner Desktop](./02-productivity-and-time/time-planner-desktop/) | Offline daily time-blocking and task planner with local SQLite persistence. | C# / WPF | 📝 Planned |
| [Health & Fitness](./03-health-and-fitness/) | [Workout Log Tracker](./03-health-and-fitness/workout-log-tracker/) | Minimal local-first exercise log, progressive overload tracker, and workout history viewer. | Python / CLI | 📝 Planned |
| [Daily Utilities](./04-daily-utilities/) | [Bulk File Renamer](./04-daily-utilities/bulk-file-renamer/) | Fast batch file renaming utility with regex, numbering, and safe dry-run previews. | Python / CLI | 📝 Planned |
| [Dev & System Helpers](./05-dev-and-system-helpers/) | [Local Backup Sync](./05-dev-and-system-helpers/local-backup-sync/) | Incremental folder backup and local mirror utility with checksum verification. | Python / CLI | 📝 Planned |

---

## 🗂️ Repository Structure

Each tool lives in its own isolated folder with its own `README.md`, `SPEC.md`, `src/`, and `assets/` so multiple languages (C# / WPF, Python, C++, Web) coexist cleanly.

- [`01-study-and-learning/`](./01-study-and-learning/) — Tools for studying, reading, note-taking, and knowledge retention.
- [`02-productivity-and-time/`](./02-productivity-and-time/) — Offline time-blocking, routines, and personal task planners.
- [`03-health-and-fitness/`](./03-health-and-fitness/) — Private workout logs, habit trackers, and wellness utilities.
- [`04-daily-utilities/`](./04-daily-utilities/) — Fast everyday desktop/CLI helpers for files and repetitive tasks.
- [`05-dev-and-system-helpers/`](./05-dev-and-system-helpers/) — Local backup, sync, diagnostics, and developer utilities.
- [`_templates/tool-template/`](./_templates/tool-template/) — Standard blueprint used when scaffolding a new tool.
- [`scripts/`](./scripts/) — Repository automation scripts (including `create_tool.py`).

---

## 🚀 Quick Start & Releases

### Download Pre-Built Binaries (No Build Required)
When a tool reaches `✅ Ready`, pre-packaged `.exe` / `.zip` builds are published on the [**GitHub Releases**](https://github.com/CetinSenkul/Mini-Life-Tools-With-Vibecoding/releases) page.

Because multiple tools share one monorepo, releases follow the tag format `<tool-slug>/v<semver>` (for example, `pdf-study-reader/v0.1.0`).

### Run from Source
1. Clone the repository:
   ```bash
   git clone https://github.com/CetinSenkul/Mini-Life-Tools-With-Vibecoding.git
   cd Mini-Life-Tools-With-Vibecoding
   ```
2. Navigate to the tool directory you want to run and follow its local `README.md`.

---

## 🛠️ Adding a New Tool

Use the zero-dependency Python generator to scaffold a new tool directly from `_templates/tool-template/`:

```bash
# Interactive mode
python scripts/create_tool.py

# Preview without creating files
python scripts/create_tool.py --category 4 --name "Quick Note CLI" --description "Fast terminal scratchpad." --stack "Python / CLI" --dry-run
```

The script automatically generates a `kebab-case` folder, fills placeholders in both `README.md` and `SPEC.md`, and prints ready-to-paste catalog rows for `README.md`, `README_TR.md`, and the category index.

---

## 🔒 Philosophy

- **100% Local-First:** Your notes, schedules, and logs stay on your own machine (SQLite / JSON / plain text).
- **Zero User Data in Git:** Databases (`*.db`, `*.sqlite*`), personal configs (`config.json`), and secrets (`.env`) are ignored globally via [`.gitignore`](./.gitignore).
- **Clean Isolation:** Every mini tool is self-contained and can be built, released, or archived independently.

---

## 🤝 Contributing & License

Contributions, bug reports, and tool ideas are welcome! Please read [CONTRIBUTING.md](./CONTRIBUTING.md) before opening a pull request.

Licensed under the [MIT License](./LICENSE).
