"""Build and verify separate payload and complete-repository SHA-256 manifests."""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FULL_MANIFEST = "MANIFEST_SHA256.txt"
PAYLOAD_MANIFEST = "PAYLOAD_MANIFEST_SHA256.txt"
PUBLISHED_ORIGINAL_PDFS = {
    "original/A_Recursive_Information_Consciousness_Cosmology.pdf",
    "original/Operationalizing_Self_Modeling_Organization.pdf",
    "original/Information_Becomes_the_Observer_Book_IV_v0_1.pdf",
}
INHERITED_BASELINE_FILES = {
    ".gitignore",
    "CITATION.cff",
    "docs/FOUNDATION.md",
    "docs/PROVENANCE.md",
    "docs/ROADMAP.md",
    "model.py",
    "test_model.py",
}
EXCLUDED_DIRS = {".git", ".lake", "__pycache__", ".pytest_cache"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo", ".tmp"}


def public_repository_files() -> list[Path]:
    result = []

    def raise_walk_error(error: OSError) -> None:
        raise error

    # Prune caches before touching child entries. Some Windows/WSL cache files
    # are inaccessible from the Windows runtime and are never public payload.
    for current, directories, filenames in os.walk(ROOT, onerror=raise_walk_error, followlinks=False):
        directories[:] = sorted(name for name in directories if name not in EXCLUDED_DIRS)
        for filename in filenames:
            path = Path(current) / filename
            relative = path.relative_to(ROOT).as_posix()
            parts = path.relative_to(ROOT).parts
            if path.suffix in EXCLUDED_SUFFIXES:
                continue
            if relative == FULL_MANIFEST:
                continue
            if parts and parts[0] == "original" and relative not in ({"original/README.md"} | PUBLISHED_ORIGINAL_PDFS):
                continue
            if parts and parts[0] in {"private_audit", "local_only", "work"}:
                continue
            if not path.is_file():
                continue
            result.append(path)
    return sorted(result, key=lambda p: p.relative_to(ROOT).as_posix())

def manifest_text(paths: list[Path], overrides: dict[str, bytes] | None = None) -> str:
    overrides = overrides or {}
    lines = []
    for path in paths:
        relative = path.relative_to(ROOT).as_posix()
        raw = overrides.get(relative, path.read_bytes())
        digest = hashlib.sha256(raw).hexdigest()
        lines.append(f"{digest}  {relative}")
    return "\n".join(lines) + "\n"


def expected_manifests() -> tuple[str, str]:
    files = public_repository_files()
    payload_files = [
        path for path in files
        if path.relative_to(ROOT).as_posix() not in INHERITED_BASELINE_FILES
        and path.relative_to(ROOT).as_posix() != PAYLOAD_MANIFEST
    ]
    payload = manifest_text(payload_files)
    full = manifest_text(files, {PAYLOAD_MANIFEST: payload.encode("utf-8")})
    return payload, full

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="verify both manifests without changing files")
    args = parser.parse_args()
    payload, full = expected_manifests()
    payload_path = ROOT / PAYLOAD_MANIFEST
    full_path = ROOT / FULL_MANIFEST
    if args.check:
        errors = []
        if not payload_path.is_file() or payload_path.read_text(encoding="utf-8") != payload:
            errors.append(f"{PAYLOAD_MANIFEST} is missing or stale")
        if not full_path.is_file() or full_path.read_text(encoding="utf-8") != full:
            errors.append(f"{FULL_MANIFEST} is missing or stale")
        if errors:
            raise SystemExit("\n".join(errors))
        print(f"verified payload ({payload.count(chr(10))} files) and complete repository manifest (excluding the manifest file itself; includes the payload manifest)")
        return
    payload_path.write_text(payload, encoding="utf-8", newline="\n")
    full_path.write_text(full, encoding="utf-8", newline="\n")
    print(f"wrote {PAYLOAD_MANIFEST} and {FULL_MANIFEST}")


if __name__ == "__main__":
    main()

