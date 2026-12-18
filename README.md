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
| [Productivity & Time](./02-productivity-and-time/) | [Time Planner Desktop](./02-productivity-and-time/time-planner-desktop/) | Offline daily time-blocking and task planner with local SQLite persistence and EN/TR language switch. | C# / WPF | 📝 Planned |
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

## 🚀 Quick Start & Easy One-Click Install (`.exe`)

Choose your Windows version below to download the ready-to-run **self-contained `.exe`** (no `.NET`, Python, or complex setup required):

<p align="left">
  <a href="https://github.com/CetinSenkul/Mini-Life-Tools-With-Vibecoding/releases">
    <img src="https://img.shields.io/badge/Install_for_Windows_11-.exe_(One--Click)-0078D6?style=for-the-badge&logo=windows11&logoColor=white" alt="Install for Windows 11 (.exe)" />
  </a>
  &nbsp;
  <a href="https://github.com/CetinSenkul/Mini-Life-Tools-With-Vibecoding/releases">
    <img src="https://img.shields.io/badge/Install_for_Windows_10-.exe_(One--Click)-005A9E?style=for-the-badge&logo=windows&logoColor=white" alt="Install for Windows 10 (.exe)" />
  </a>
</p>

<!-- Once release assets are uploaded, replace the links above with direct download URLs:
  Windows 11: https://github.com/CetinSenkul/Mini-Life-Tools-With-Vibecoding/releases/download/time-planner-desktop%2Fv1.0.0/TimePlannerDesktop-win11-x64.exe
  Windows 10: https://github.com/CetinSenkul/Mini-Life-Tools-With-Vibecoding/releases/download/time-planner-desktop%2Fv1.0.0/TimePlannerDesktop-win10-x64.exe
-->

**3-Step Setup (Zero Friction):**
1. Click **Install for Windows 11** or **Install for Windows 10** above and pick the latest `.exe` file from [**GitHub Releases**](https://github.com/CetinSenkul/Mini-Life-Tools-With-Vibecoding/releases).
2. Double-click the downloaded `.exe` — it runs immediately without extra runtimes or admin privileges.
3. *(First launch only)* If Windows SmartScreen warns about an unsigned open-source app, click **More info → Run anyway**.

> **Release Tag Format:** Because multiple tools share one monorepo, releases use `<tool-slug>/v<semver>` (for example, `time-planner-desktop/v1.0.0`).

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
