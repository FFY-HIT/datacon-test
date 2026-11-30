#!/usr/bin/env python3
"""Replace online APT steps in verified task Dockerfiles with a loaded image."""

import hashlib
import re
import sys
from pathlib import Path


EXPECTED = {
    "CVE-2023-50387": "525d7004660e9cfb5ba09493d134aaf60a01f4573592d6b600b7722ce5ea2f68",
    "CVE-2023-5679": "525d7004660e9cfb5ba09493d134aaf60a01f4573592d6b600b7722ce5ea2f68",
    "CVE-2025-40775": "f035d5d10fae2e07c1af8108bc485f08f54b590f07f2b3f34ce805848816aed9",
    "CVE-2025-13878": "4bdd3f93b7c0adeb781f1df465c5f0914efdd547552445ca744596c5c7af81b2",
    "CVE-2026-5946": "2f4a292b1c6d250017f2dd32b0a815e19afc0d867e4ac5cd28a779fb2388933e",
    "CVE-2026-10822": "d2cfedcc9b1b925237b9f0edfc346c9f802d5743a4fed478662f6149c7cb6ef9",
    "CVE-2026-13204": "e4847cb99dfc7ea24620266d2b645ff26055df5ad2bc6f905173dadd0f4792cf",
    "CVE-2026-37457": "156229b75d7bf9bb06e4e9dae71fff689d9692e927c99fe81e33dae7bff01635",
}
OFFLINE_IMAGE = "datacon-offline/python-builddeps:2026-11-30"
APT_BLOCK = re.compile(r"(?ms)^RUN apt-get update\b.*?rm -rf /var/lib/apt/lists/\*\s*\n")


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python offline/prepare.py /path/to/extracted/datacon")
    tasks = Path(sys.argv[1]).resolve() / "tasks"
    if not tasks.is_dir():
        raise SystemExit(f"Task directory missing: {tasks}")

    changes = []
    for cve, expected in EXPECTED.items():
        path = tasks / cve / "Dockerfile"
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise SystemExit(f"Unexpected Dockerfile content; no files changed: {path}")
        source = raw.decode("utf-8")
        if not source.startswith("FROM python:3.11-slim\n"):
            raise SystemExit(f"Unexpected base image; no files changed: {path}")
        edited = source.replace("FROM python:3.11-slim\n", f"FROM {OFFLINE_IMAGE}\n", 1)
        edited, count = APT_BLOCK.subn("", edited, count=1)
        if count != 1:
            raise SystemExit(f"APT block not found; no files changed: {path}")
        if path.with_name("Dockerfile.online").exists():
            raise SystemExit(f"Backup already exists; no files changed: {path}")
        changes.append((path, raw, edited.encode("utf-8")))

    for path, original, edited in changes:
        backup = path.with_name("Dockerfile.online")
        backup.write_bytes(original)
        path.write_bytes(edited)
        print(f"Prepared {path.parent.name}")
    print(f"Prepared {len(changes)} verified task Dockerfiles for offline builds.")


if __name__ == "__main__":
    main()
