# Contributing to Mini Life Tools With Vibecoding

Thank you for considering contributing! This monorepo collects independent, local-first desktop and CLI utilities across multiple tech stacks. Please follow these guidelines to keep the repository clean and consistent.

## 1. Repository Conventions

- **Folder Naming:** Always use `kebab-case` (e.g., `pdf-study-reader`, `pomodoro-timer`).
- **Isolation:** Each tool lives completely inside its own directory (`<category>/<tool-slug>/`). Tools must not share build artifacts or hidden global state.
- **Required Files per Tool:**
  - `README.md` — overview, features, tech stack, prerequisites, usage, and screenshots.
  - `SPEC.md` — problem statement, MVP requirements, local storage model, and roadmap.
  - `src/` — source code and project files.
  - `assets/` — screenshots, icons, or demo GIFs (at least **1 screenshot or GIF** is required before marking a tool `✅ Ready`).
- **Local-First & Privacy:** Never commit personal databases (`*.db`, `*.sqlite*`), local config files (`config.json`), or API keys/secrets (`.env`, `secrets.json`). Provide `config.example.json` or `.env.example` when configuration is needed.

## 2. Adding a New Tool

Use the built-in scaffolding script (requires only Python 3 standard library):

```bash
python scripts/create_tool.py
```

Or pass arguments directly:

```bash
python scripts/create_tool.py \
  --category 2 \
  --name "Pomodoro Timer" \
  --description "Minimalist local-first focus timer with session logs." \
  --stack "Python / CLI" \
  --prerequisites "Python 3.11+"
```

After scaffolding:
1. Update `README.md` (English catalog), `README_TR.md` (Turkish catalog), and the relevant category `README.md` using the table rows printed by the script.
2. Implement the tool inside `src/` and document its architecture in `SPEC.md`.
3. Add a screenshot or demo GIF inside `assets/` and uncomment the image line in the tool's `README.md`.

## 3. Commit Message Format

Follow [Conventional Commits](https://www.conventionalcommits.org/) scoped to the tool or repo area:

```text
<type>(<scope>): <short imperative summary>
```

Examples:
- `feat(pdf-study-reader): add highlight export to markdown`
- `fix(bulk-file-renamer): handle Turkish and Unicode filenames`
- `docs(root): update catalog status for workout-log-tracker`
- `chore(scripts): add dry-run flag to create_tool.py`

## 4. Monorepo Release Tag Standard

Because multiple independent tools share a single GitHub **Releases** page, every release tag must be prefixed with the tool's folder slug:

```text
<tool-slug>/v<major>.<minor>.<patch>
```

Examples:
- `pdf-study-reader/v0.1.0`
- `bulk-file-renamer/v1.0.0`
- `time-planner-desktop/v0.2.1`

Attach ready-to-use binaries (`.exe`, `.zip`, etc.) and short release notes to each GitHub Release so end users can run tools without building from source.

## 5. Pull Requests

1. Fork the repository and create a feature branch (`feat/<tool-slug>-<topic>`).
2. Keep each PR focused on a single tool or repository-level improvement.
3. Verify `.gitignore` excludes all build outputs and local data files (`git status`).
4. Fill out the Pull Request template completely.
