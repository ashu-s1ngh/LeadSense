from pathlib import Path
import runpy


ROOT = Path(__file__).resolve().parents[1]
SCANNER = runpy.run_path(str(ROOT / ".github" / "scripts" / "check_secrets.py"))


def test_secret_scanner_detects_common_credential_shapes():
    samples = [
        (b"gh" + b"p_" + b"A" * 36, "GitHub classic token"),
        (b"github_" + b"pat_" + b"A" * 30, "GitHub fine-grained token"),
        (b"-" * 5 + b"BEGIN PRIVATE KEY-----", "private-key header"),
        (
            b"https://discord.com/api/" + b"webhooks/" + b"123456789012345678/" + b"A" * 30,
            "Discord webhook",
        ),
    ]

    for sample, expected in samples:
        assert expected in SCANNER["find_secret_types"](sample)


def test_secret_scanner_finds_no_credentials_in_repository_worktree():
    scanned, findings = SCANNER["scan_repository"]()

    assert scanned > 0
    assert findings == []
