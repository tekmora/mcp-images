#!/usr/bin/env python3
# SPDX-License-Identifier: EUPL-1.2
"""Refuse a publish workflow that needs a stored credential or a self-hosted runner.

Allow-list: the only secret is GITHUB_TOKEN, and every runs-on is a GitHub-hosted
ubuntu label. --self-test proves both refusals on planted copies.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ALLOWED_SECRETS = {"GITHUB_TOKEN"}
HOSTED_RUNNER = re.compile(r"^ubuntu-\d+\.\d+$")
SECRET_REF = re.compile(r"secrets\.([A-Za-z0-9_]+)")
RUNS_ON = re.compile(r"^\s*runs-on:\s*(.+?)\s*$", re.MULTILINE)


def findings(text: str) -> list[str]:
    out = []
    for name in sorted(set(SECRET_REF.findall(text)) - ALLOWED_SECRETS):
        out.append(f"secret {name} is not on the allow-list {sorted(ALLOWED_SECRETS)}")
    for label in RUNS_ON.findall(text):
        if not HOSTED_RUNNER.match(label):
            out.append(f"runs-on {label} is not a GitHub-hosted ubuntu label")
    if not RUNS_ON.findall(text):
        out.append("no runs-on found")
    return out


def self_test(text: str) -> int:
    planted = {
        "stored secret": text.replace("${{ secrets.GITHUB_TOKEN }}", "${{ secrets.HARBOR_ROBOT_TOKEN }}"),
        "self-hosted runner": RUNS_ON.sub("    runs-on: arc-cauda-tekmora-mcp-images", text, count=1),
    }
    failed = 0
    for name, body in planted.items():
        if body == text or not findings(body):
            print(f"self-test: planted {name} was not refused", file=sys.stderr)
            failed = 1
        else:
            print(f"self-test: planted {name} refused")
    return failed


def main() -> int:
    args = [a for a in sys.argv[1:] if a != "--self-test"]
    path = Path(args[0] if args else ".github/workflows/publish.yml")
    text = path.read_text(encoding="utf-8")
    problems = findings(text)
    for p in problems:
        print(f"{path}: {p}", file=sys.stderr)
    rc = 1 if problems else 0
    if "--self-test" in sys.argv[1:]:
        rc |= self_test(text)
    if rc == 0:
        print(f"{path}: GITHUB_TOKEN only, GitHub-hosted runners only")
    return rc


if __name__ == "__main__":
    sys.exit(main())
