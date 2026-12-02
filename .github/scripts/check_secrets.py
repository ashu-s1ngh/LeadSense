"""Scan tracked and unignored worktree files for common credential patterns."""

import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PATTERNS = (
    ("GitHub classic token", re.compile(rb"(?<![A-Za-z0-9])gh" + rb"p_[A-Za-z0-9]{20,}")),
    ("GitHub fine-grained token", re.compile(rb"(?<![A-Za-z0-9])github_" + rb"pat_[A-Za-z0-9_]{20,}")),
    ("private-key header", re.compile(b"-" * 5 + b"BEGIN")),
    (
        "Discord webhook",
        re.compile(rb"https://discord\.com/api/" + rb"webhooks/[0-9]{10,}/[A-Za-z0-9_-]{20,}"),
    ),
)


def find_secret_types(content: bytes) -> list[str]:
    return [name for name, pattern in PATTERNS if pattern.search(content)]


def scan_repository(root: Path = ROOT) -> tuple[int, list[str]]:
    listed = subprocess.run(
        ["git", "ls-files", "-co", "--exclude-standard", "-z"],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
    ).stdout
    scanned = 0
    findings = []
    for raw_path in listed.split(b"\0"):
        if not raw_path:
            continue
        relative = os.fsdecode(raw_path)
        path = root / relative
        if path.is_symlink():
            content = os.readlink(path).encode("utf-8", errors="surrogateescape")
        elif path.is_file():
            content = path.read_bytes()
        else:
            continue
        scanned += 1
        secret_types = find_secret_types(content)
        if secret_types:
            findings.append(f"{relative}: {', '.join(secret_types)}")
    return scanned, findings


def main() -> int:
    scanned, findings = scan_repository()
    if findings:
        for finding in findings:
            print(f"Potential secret found: {finding}")
        return 1
    print(f"Secret scan passed ({scanned} files checked).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
