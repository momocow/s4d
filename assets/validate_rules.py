#!/usr/bin/env python3
"""Validate the DDD rule packs shipped under assets/rules/.

Consumes:
  - assets/rules/core/*.md              (### CORE-<n>: ... entries)
  - assets/rules/<pack>/*.md            (### <PREFIX>-<n>: ... entries, the
                                        directory named by each pack's `dir`
                                        in assets/registry.yaml)
  - assets/registry.yaml               (pack -> dir registry)

Each pack is a DIRECTORY of one or more `.md` files. A pack's rules MAY be
split across any number of files in its directory; the pack is validated as
the union of those files (file boundaries and glob order carry no meaning,
since rules are keyed by id). Files are read in sorted order for deterministic
output.

Checks performed (all four must pass):
  1. Parse every "### <ID>:" header from every `.md` file in rules/core/ and
     in each registry pack's directory.
  2. Assert rule ids are unique across core + all pack files combined.
  3. Assert every "- **Refines:** <id>" line (other than "none") resolves
     to a known id from the combined set.
  4. Assert every registry pack's `dir` exists on disk (and is non-empty), and
     that every id defined under that directory belongs to the pack's expected
     id-namespace prefix.

     Prefix rule (design choice — documented here since the brief left it
     open): the expected prefix for a pack is derived purely from the
     pack's `id` field in registry.yaml, not from the ids actually found
     in its files — that way a typo'd/misnamed id in the pack is caught
     rather than silently accepted. We take the pack id, strip any
     non-alphanumeric characters, uppercase it, and take the first 4
     characters. Example: pack id "nestjs" -> "NESTJS" -> "NEST", so every
     id under rules/nestjs/ must match "NEST-<n>".

Prints "ok" and exits 0 when every check passes. Otherwise prints one
"violation: ..." line per problem found and exits 1. Paths are resolved
relative to this script's own directory, so it can be invoked from any
cwd; the registry's pack `dir` entries are relative to that same
assets/ directory.
"""
import re
import sys
from pathlib import Path

import yaml

ASSETS_DIR = Path(__file__).resolve().parent
CORE_DIR = ASSETS_DIR / "rules" / "core"
REGISTRY_FILE = ASSETS_DIR / "registry.yaml"

ID_HEADER_RE = re.compile(r"^### ([A-Z]+-\d+):")
REFINES_RE = re.compile(r"^-\s*\*\*Refines:\*\*\s*(\S+)", re.IGNORECASE)

PREFIX_LEN = 4


def md_files(directory: Path):
    """Return the sorted list of `.md` files directly under directory."""
    return sorted(directory.glob("*.md"))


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
    '<!-- Rule entry format: ... -->' template comment at the top of a
    file (which itself contains a literal '- **Refines:** ...' example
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
    chars), not from the files' actual ids.
    """
    cleaned = re.sub(r"[^A-Za-z0-9]", "", pack_id or "").upper()
    return cleaned[:PREFIX_LEN]


def main() -> int:
    violations = []

    if not CORE_DIR.is_dir() or not md_files(CORE_DIR):
        print(f"violation: core rules directory not found or empty: {CORE_DIR}")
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

    # --- Check 1 + 4a (dir exists) + 4b (prefix): collect ids per source ---
    all_ids = {}  # id -> source path (str), first definition wins for reporting

    def register_ids(ids, source: Path):
        for rid in ids:
            if rid in all_ids:
                violations.append(
                    f"duplicate id {rid!r} in {source} (already defined in {all_ids[rid]})"
                )
            else:
                all_ids[rid] = str(source)

    # `.md` files to scan for Refines targets in check 3.
    rule_files = list(md_files(CORE_DIR))
    for f in md_files(CORE_DIR):
        register_ids(parse_ids(f), f)

    for pack in packs:
        pack_id = pack.get("id")
        rel_dir = pack.get("dir")
        if not pack_id:
            violations.append(f"registry entry missing 'id': {pack!r}")
            continue
        if not rel_dir:
            violations.append(f"pack {pack_id!r} has no 'dir' entry in registry.yaml")
            continue

        dir_path = ASSETS_DIR / rel_dir
        if not dir_path.is_dir():
            violations.append(f"pack {pack_id!r} dir does not exist: {dir_path}")
            continue
        pack_md = md_files(dir_path)
        if not pack_md:
            violations.append(f"pack {pack_id!r} dir has no .md files: {dir_path}")
            continue
        rule_files.extend(pack_md)

        prefix = expected_prefix(pack_id)
        for f in pack_md:
            pack_ids = parse_ids(f)
            register_ids(pack_ids, f)
            for rid in pack_ids:
                if not rid.startswith(f"{prefix}-"):
                    violations.append(
                        f"pack {pack_id!r}: id {rid!r} in {f} does not match "
                        f"expected prefix {prefix!r} (derived from pack id {pack_id!r})"
                    )

    # --- Check 3: every Refines target resolves to a known id ---
    for source in rule_files:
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
