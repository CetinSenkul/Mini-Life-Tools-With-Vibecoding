#!/usr/bin/env python3
"""Scaffold a new local-first tool inside the Mini-Life-Tools-With-Vibecoding monorepo.

Uses only the Python 3 standard library.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import unicodedata
from pathlib import Path

DEFAULT_OWNER = "CetinSenkul"
DEFAULT_REPO = "Mini-Life-Tools-With-Vibecoding"

CATEGORIES: dict[str, dict[str, str]] = {
    "1": {
        "folder": "01-study-and-learning",
        "en": "Study & Learning",
        "tr": "Ders & Öğrenme",
    },
    "2": {
        "folder": "02-productivity-and-time",
        "en": "Productivity & Time",
        "tr": "Üretkenlik & Zaman",
    },
    "3": {
        "folder": "03-health-and-fitness",
        "en": "Health & Fitness",
        "tr": "Sağlık & Fitness",
    },
    "4": {
        "folder": "04-daily-utilities",
        "en": "Daily Utilities",
        "tr": "Günlük Araçlar",
    },
    "5": {
        "folder": "05-dev-and-system-helpers",
        "en": "Dev & System Helpers",
        "tr": "Geliştirici & Sistem",
    },
}

TURKISH_CHAR_MAP = str.maketrans(
    {
        "ç": "c",
        "Ç": "c",
        "ğ": "g",
        "Ğ": "g",
        "ı": "i",
        "İ": "i",
        "I": "i",
        "ö": "o",
        "Ö": "o",
        "ş": "s",
        "Ş": "s",
        "ü": "u",
        "Ü": "u",
    }
)


def slugify(text: str) -> str:
    """Convert a display name (including Turkish characters) into a kebab-case ASCII slug."""
    normalized = text.strip().translate(TURKISH_CHAR_MAP)
    normalized = unicodedata.normalize("NFKD", normalized)
    ascii_only = normalized.encode("ascii", "ignore").decode("ascii").lower()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_only).strip("-")
    return slug


def resolve_category(value: str | None) -> dict[str, str]:
    """Resolve a category by menu number (1-5) or folder name, prompting interactively if needed."""
    if value is not None:
        key = value.strip()
        if key in CATEGORIES:
            return CATEGORIES[key]
        for cat in CATEGORIES.values():
            if cat["folder"] == key:
                return cat
        valid = ", ".join(f"{k} ({v['folder']})" for k, v in CATEGORIES.items())
        raise ValueError(f"Invalid category '{value}'. Choose one of: {valid}")

    print("\nSelect a category:")
    for key, cat in CATEGORIES.items():
        print(f"  {key}. {cat['en']} ({cat['folder']})")

    while True:
        choice = input("Category [1-5]: ").strip()
        if choice in CATEGORIES:
            return CATEGORIES[choice]
        print("Invalid selection. Please enter a number from 1 to 5.")


def prompt_required(label: str, current: str | None) -> str:
    """Return provided value or prompt interactively until a non-empty string is given."""
    if current is not None and current.strip():
        return current.strip()
    while True:
        val = input(f"{label}: ").strip()
        if val:
            return val
        print(f"{label} cannot be empty.")


def prompt_optional(label: str, current: str | None, default: str) -> str:
    """Return provided value or prompt interactively with a default."""
    if current is not None:
        return current.strip() or default
    val = input(f"{label} [{default}]: ").strip()
    return val or default


def render_placeholders(content: str, replacements: dict[str, str]) -> str:
    """Replace all {{PLACEHOLDER}} tokens in template content."""
    rendered = content
    for token, value in replacements.items():
        rendered = rendered.replace(token, value)
    return rendered


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Scaffold a new tool folder from _templates/tool-template/."
    )
    parser.add_argument(
        "-c",
        "--category",
        help="Category number (1-5) or folder name (e.g., 01-study-and-learning).",
    )
    parser.add_argument("-n", "--name", help="Display name of the tool (e.g., 'Pomodoro Timer').")
    parser.add_argument("-d", "--description", help="One-sentence summary of the tool.")
    parser.add_argument("-s", "--stack", help="Tech stack (e.g., 'C# / WPF', 'Python / CLI').")
    parser.add_argument(
        "-p",
        "--prerequisites",
        help="Runtime/SDK prerequisites (optional, defaults to 'TBD').",
    )
    parser.add_argument(
        "--owner",
        default=DEFAULT_OWNER,
        help=f"GitHub username/owner for Releases URL (default: {DEFAULT_OWNER}).",
    )
    parser.add_argument(
        "--repo",
        default=DEFAULT_REPO,
        help=f"GitHub repository name for Releases URL (default: {DEFAULT_REPO}).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview target directory, slug, and catalog rows without creating any files.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    repo_root = Path(__file__).resolve().parent.parent
    template_dir = repo_root / "_templates" / "tool-template"

    if not template_dir.is_dir():
        print(f"Error: Template directory not found at {template_dir}", file=sys.stderr)
        return 1

    try:
        category = resolve_category(args.category)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    interactive_missing = any(v is None for v in (args.name, args.description, args.stack))
    tool_name = prompt_required("Tool Name (e.g., Pomodoro Timer)", args.name)
    tool_slug = slugify(tool_name)
    if not tool_slug:
        print("Error: Could not derive a valid kebab-case folder slug from tool name.", file=sys.stderr)
        return 1

    short_description = prompt_required("Short Description (1 sentence)", args.description)
    tech_stack = prompt_required("Tech Stack (e.g., C# / WPF, Python / CLI)", args.stack)
    if args.prerequisites is not None:
        prerequisites = args.prerequisites.strip() or "TBD"
    elif interactive_missing:
        prerequisites = prompt_optional("Prerequisites (e.g., .NET 8 SDK, Python 3.11+)", None, "TBD")
    else:
        prerequisites = "TBD"

    category_folder = category["folder"]
    target_dir = repo_root / category_folder / tool_slug

    if target_dir.exists():
        print(f"Error: Target directory already exists and will not be overwritten: {target_dir}", file=sys.stderr)
        return 1

    replacements = {
        "{{TOOL_NAME}}": tool_name,
        "{{TOOL_SLUG}}": tool_slug,
        "{{SHORT_DESCRIPTION}}": short_description,
        "{{TECH_STACK}}": tech_stack,
        "{{PREREQUISITES}}": prerequisites,
        "{{GITHUB_USERNAME}}": args.owner,
        "{{REPO_NAME}}": args.repo,
    }

    template_files = sorted(
        p.relative_to(template_dir) for p in template_dir.rglob("*") if p.is_file()
    )

    if args.dry_run:
        print("\n[DRY RUN] No files were created.")
        print(f"  Category : {category_folder}")
        print(f"  Tool Name: {tool_name}")
        print(f"  Slug     : {tool_slug}")
        print(f"  Target   : {target_dir}")
        print("  Files to create:")
        for rel_path in template_files:
            print(f"    - {category_folder}/{tool_slug}/{rel_path.as_posix()}")
    else:
        shutil.copytree(template_dir, target_dir)
        for doc_name in ("README.md", "SPEC.md"):
            doc_path = target_dir / doc_name
            if doc_path.is_file():
                content = doc_path.read_text(encoding="utf-8")
                updated = render_placeholders(content, replacements)
                doc_path.write_text(updated, encoding="utf-8", newline="\n")
        print(f"\nCreated new tool scaffold at: {target_dir}")

    en_root_row = (
        f"| [{category['en']}](./{category_folder}/) "
        f"| [{tool_name}](./{category_folder}/{tool_slug}/) "
        f"| {short_description} | {tech_stack} | 📝 Planned |"
    )
    tr_root_row = (
        f"| [{category['tr']}](./{category_folder}/) "
        f"| [{tool_name}](./{category_folder}/{tool_slug}/) "
        f"| {short_description} | {tech_stack} | 📝 Planned |"
    )
    cat_row = (
        f"| [{tool_name}](./{tool_slug}/) "
        f"| {short_description} | {tech_stack} | 📝 Planned |"
    )

    print("\n--- Paste into root README.md ---")
    print(en_root_row)
    print("\n--- Paste into root README_TR.md ---")
    print(tr_root_row)
    print(f"\n--- Paste into {category_folder}/README.md ---")
    print(cat_row)
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
