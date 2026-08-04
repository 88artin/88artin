"""Validate the public GitHub profile repository without network access."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".md", ".svg", ".py", ".txt", ".gitignore"}
REQUIRED_FILES = {
    "README.md",
    "LICENSE",
    ".gitignore",
    "assets/profile-banner.svg",
    "assets/csv-cleaner-card.svg",
    "assets/invoice-desk-card.svg",
    "assets/csv-cleaner-screenshot.png",
    "assets/invoice-desk-screenshot.png",
    "docs/project-facts.md",
    "docs/publication-checklist.md",
    "scripts/validate_profile.py",
}
FORBIDDEN_PATTERNS = {
    "Windows absolute path": re.compile(r"[A-Za-z]:\\"),
    "GitHub token": re.compile(
        r"(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})"
    ),
    "OpenAI-style key": re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
    "AWS access key": re.compile(r"AKIA[0-9A-Z]{16}"),
    "private key": re.compile(
        r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"
    ),
}


def text_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.name == ".gitignore" or path.suffix.lower() in TEXT_SUFFIXES:
            files.append(path)
    return sorted(files)


def validate_utf8(files: list[Path], errors: list[str]) -> dict[Path, str]:
    contents: dict[Path, str] = {}
    for path in files:
        try:
            contents[path] = path.read_text(encoding="utf-8")
        except UnicodeDecodeError as error:
            errors.append(f"{path.relative_to(ROOT)} is not valid UTF-8: {error}")
    return contents


def validate_markdown_links(
    contents: dict[Path, str], errors: list[str]
) -> None:
    link_pattern = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    for path, text in contents.items():
        if path.suffix.lower() != ".md":
            continue
        for raw_target in link_pattern.findall(text):
            target = raw_target.strip().split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            linked = (path.parent / target).resolve()
            if ROOT not in linked.parents and linked != ROOT:
                errors.append(
                    f"{path.relative_to(ROOT)} links outside the public repository: "
                    f"{raw_target}"
                )
            elif not linked.exists():
                errors.append(
                    f"{path.relative_to(ROOT)} has a missing link: {raw_target}"
                )


def main() -> int:
    errors: list[str] = []

    for relative in sorted(REQUIRED_FILES):
        if not (ROOT / relative).is_file():
            errors.append(f"Missing required file: {relative}")

    files = text_files()
    contents = validate_utf8(files, errors)

    for path, text in contents.items():
        relative = path.relative_to(ROOT)
        for label, pattern in FORBIDDEN_PATTERNS.items():
            if pattern.search(text):
                errors.append(f"{relative} contains a possible {label}")
        private_folder = "freelance-sales" + "-kit/"
        if private_folder in text and path.name != ".gitignore":
            errors.append(f"{relative} references a private-folder path")

    for svg in sorted((ROOT / "assets").glob("*.svg")):
        try:
            ElementTree.parse(svg)
        except ElementTree.ParseError as error:
            errors.append(f"{svg.relative_to(ROOT)} is invalid XML: {error}")

    validate_markdown_links(contents, errors)

    readme = contents.get(ROOT / "README.md", "")
    required_urls = (
        "https://github.com/88artin/csv-data-cleaner-pro",
        "https://github.com/88artin/invoice-desk-pro",
        "https://github.com/88artin/invoice-desk-pro/releases/tag/v1.0.0",
    )
    for url in required_urls:
        if url not in readme:
            errors.append(f"README.md is missing required URL: {url}")

    if errors:
        print("Profile validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(
        "Profile validation passed: required files, UTF-8 text, local links, "
        "SVG XML, public paths, and repository URLs are valid."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
