#!/usr/bin/env python3
"""Validate the DDD rule packs shipped under assets/rules/.

Consumes:
  - assets/rules/core.md              (### CORE-<n>: ... entries)
  - assets/rules/frameworks/*.md       (### <PREFIX>-<n>: ... entries, listed
                                        via assets/registry.yaml)
  - assets/registry.yaml               (pack -> file registry)

Checks performed (all four must pass):
  1. Parse every "### <ID>:" header from core.md and from each registry
     pack's file.
  2. Assert rule ids are unique across core.md + all pack files combined.
  3. Assert every "- **Refines:** <id>" line (other than "none") resolves
     to a known id from the combined set.
  4. Assert every registry pack's `file` exists on disk, and that every id
     defined in that file belongs to the pack's expected id-namespace
     prefix.

     Prefix rule (design choice — documented here since the brief left it
     open): the expected prefix for a pack is derived purely from the
     pack's `id` field in registry.yaml, not from the ids actually found
     in its file — that way a typo'd/misnamed id in the pack file is
     caught rather than silently accepted. We take the pack id, strip any
     non-alphanumeric characters, uppercase it, and take the first 4
     characters. Example: pack id "nestjs" -> "NESTJS" -> "NEST", so every
     id in rules/frameworks/nestjs.md must match "NEST-<n>".

Prints "ok" and exits 0 when every check passes. Otherwise prints one
"violation: ..." line per problem found and exits 1. Paths are resolved
relative to this script's own directory, so it can be invoked from any
cwd; the registry's pack `file` entries are relative to that same
assets/ directory.
"""
import re
import sys
from pathlib import Path

import yaml

ASSETS_DIR = Path(__file__).resolve().parent
CORE_FILE = ASSETS_DIR / "rules" / "core.md"
REGISTRY_FILE = ASSETS_DIR / "registry.yaml"

ID_HEADER_RE = re.compile(r"^### ([A-Z]+-\d+):")
REFINES_RE = re.compile(r"^-\s*\*\*Refines:\*\*\s*(\S+)", re.IGNORECASE)

PREFIX_LEN = 4


def parse_ids(path: Path):
    """Return the list of rule ids defined by '### <ID>:' headers in path."""
    ids = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = ID_HEADER_RE.match(line)
        if m:
            ids.append(m.group(1))
    return ids


def parse_refines(path: Path):
    """Return [(owning_id, refines_target), ...] for non-'none' Refines lines.

    Lines before the first real '### <ID>:' header are ignored, so the
    '<!-- Rule entry format: ... -->' template comment at the top of these
    files (which itself contains a literal '- **Refines:** ...' example
    line) is not mistaken for a real rule.
    """
    pairs = []
    current_id = None
    for line in path.read_text(encoding="utf-8").splitlines():
        header = ID_HEADER_RE.match(line)
        if header:
            current_id = header.group(1)
            continue
        if current_id is None:
            continue
        m = REFINES_RE.match(line.strip())
        if m:
            target = m.group(1).strip()
            if target.lower() != "none":
                pairs.append((current_id, target))
    return pairs


def expected_prefix(pack_id: str) -> str:
    """Derive the required id-namespace prefix for a registry pack id.

    See module docstring, check 4, for the rationale: derived from the
    pack id itself (uppercased, non-alnum stripped, first PREFIX_LEN
    chars), not from the file's actual ids.
    """
    cleaned = re.sub(r"[^A-Za-z0-9]", "", pack_id or "").upper()
    return cleaned[:PREFIX_LEN]


def main() -> int:
    violations = []

    if not CORE_FILE.is_file():
        print(f"violation: core rules file not found: {CORE_FILE}")
        return 1

    if not REGISTRY_FILE.is_file():
        print(f"violation: registry file not found: {REGISTRY_FILE}")
        return 1

    try:
        with REGISTRY_FILE.open(encoding="utf-8") as f:
            registry = yaml.safe_load(f) or {}
    except yaml.YAMLError as exc:
        print(f"violation: could not parse {REGISTRY_FILE}: {exc}")
        return 1

    packs = registry.get("packs") or []

    # --- Check 1 + 4a (file exists) + 4b (prefix): collect ids per source ---
    all_ids = {}  # id -> source path (str), first definition wins for reporting

    def register_ids(ids, source: Path):
        for rid in ids:
            if rid in all_ids:
                violations.append(
                    f"duplicate id {rid!r} in {source} (already defined in {all_ids[rid]})"
                )
            else:
                all_ids[rid] = str(source)

    core_ids = parse_ids(CORE_FILE)
    register_ids(core_ids, CORE_FILE)

    pack_files = []  # list of resolved Paths for packs whose file exists
    for pack in packs:
        pack_id = pack.get("id")
        rel_file = pack.get("file")
        if not pack_id:
            violations.append(f"registry entry missing 'id': {pack!r}")
            continue
        if not rel_file:
            violations.append(f"pack {pack_id!r} has no 'file' entry in registry.yaml")
            continue

        file_path = ASSETS_DIR / rel_file
        if not file_path.is_file():
            violations.append(f"pack {pack_id!r} file does not exist: {file_path}")
            continue
        pack_files.append(file_path)

        pack_ids = parse_ids(file_path)
        prefix = expected_prefix(pack_id)
        register_ids(pack_ids, file_path)
        for rid in pack_ids:
            if not rid.startswith(f"{prefix}-"):
                violations.append(
                    f"pack {pack_id!r}: id {rid!r} in {file_path} does not match "
                    f"expected prefix {prefix!r} (derived from pack id {pack_id!r})"
                )

    # --- Check 3: every Refines target resolves to a known id ---
    for source in [CORE_FILE] + pack_files:
        for owner_id, target in parse_refines(source):
            if target not in all_ids:
                violations.append(
                    f"{owner_id or '<unknown>'} in {source}: Refines target {target!r} "
                    "does not resolve to a known id"
                )

    if violations:
        for v in violations:
            print(f"violation: {v}")
        return 1

    print("ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
