#!/usr/bin/env python3
"""Validate the DDD rule packs shipped under assets/rules/.

Consumes:
  - assets/rules/core/**/*.md           (### <CONCEPT>-<n>: ... entries, in
                                        phase-first subfolders modeling/ +
                                        implementation/; discovered recursively)
  - assets/rules/<pack>/*.md            (### <PACK>:<CONCEPT>-<n>: ... entries,
                                        the directory named by each pack's `dir`
                                        in assets/registry.yaml)
  - assets/registry.yaml               (pack -> dir registry)

Each pack is a DIRECTORY of one or more `.md` files. A pack's rules MAY be
split across any number of files in its directory; the pack is validated as
the union of those files (file boundaries and glob order carry no meaning,
since rules are keyed by id). Files are read in sorted order for deterministic
output.

Rule ids are CONCEPT-prefixed. Core ids are bare — `<CONCEPT>-<n>` (e.g.
`ENT-1`, `VO-3`, `AGG-5`). Framework-pack ids are namespaced by the pack's
registry id, uppercased — `<PACK>:<CONCEPT>-<n>` (e.g. `NEST:ENT-1`).

Checks performed (all must pass):
  1. Parse every "### <ID>:" header from every `.md` file in rules/core/ and
     in each registry pack's directory.
  2. Rule ids are unique across core + all pack files combined.
  3. Every "- **Refines:** <id>" line (other than "none") resolves to a known
     id from the combined set.
  4. Every id under rules/core/ is BARE (no `<PACK>:` namespace), and every id
     under a framework pack's `dir` is namespaced with that pack's id
     (uppercased) followed by ':'.
  5. Every rule (core + packs) declares a "- **Severity:**" whose value is one
     of error/warn/info.

Prints "ok" and exits 0 when every check passes. Otherwise prints one
"violation: ..." line per problem found and exits 1. Paths are resolved
relative to this script's own directory.
"""
import re
import sys
from pathlib import Path

import yaml

ASSETS_DIR = Path(__file__).resolve().parent
CORE_DIR = ASSETS_DIR / "rules" / "core"
REGISTRY_FILE = ASSETS_DIR / "registry.yaml"

# An id is an optional "<PACK>:" namespace followed by "<CONCEPT>-<n>".
ID_HEADER_RE = re.compile(r"^### ((?:[A-Z]+:)?[A-Z]+-\d+):")
REFINES_RE = re.compile(r"^-\s*\*\*Refines:\*\*\s*(\S+)", re.IGNORECASE)
SEVERITY_RE = re.compile(r"^-\s*\*\*Severity:\*\*\s*(\S+)", re.IGNORECASE)
ALLOWED_SEVERITIES = {"error", "warn", "info"}


def md_files(directory: Path):
    """Return the sorted list of `.md` files under directory (recursively).

    Core rules live in phase-first subfolders (rules/core/modeling/,
    rules/core/implementation/); framework packs are flat. rglob handles both.
    """
    return sorted(directory.rglob("*.md"))


_LINES_CACHE = {}


def file_lines(path: Path):
    """Return the file's lines, reading each path from disk at most once.

    parse_ids / parse_refines / parse_severities all walk the same files, so
    caching avoids re-reading each rule file three times per validation run.
    """
    key = str(path)
    if key not in _LINES_CACHE:
        _LINES_CACHE[key] = path.read_text(encoding="utf-8").splitlines()
    return _LINES_CACHE[key]


def parse_ids(path: Path):
    """Return the list of rule ids defined by '### <ID>:' headers in path."""
    ids = []
    for line in file_lines(path):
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
    for line in file_lines(path):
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


def parse_severities(path: Path):
    """Return {rule_id: severity_or_None} for each '### <ID>:' block in path.

    Like parse_refines, lines before the first real '### <ID>:' header are
    ignored, so the '<!-- Rule entry format: ... -->' template comment (which
    contains a literal '- **Severity:** ...' example) is not parsed as a rule.
    """
    result = {}
    current_id = None
    for line in file_lines(path):
        header = ID_HEADER_RE.match(line)
        if header:
            current_id = header.group(1)
            result.setdefault(current_id, None)
            continue
        if current_id is None:
            continue
        m = SEVERITY_RE.match(line.strip())
        if m:
            result[current_id] = m.group(1).strip()
    return result


NS_LEN = 4


def pack_namespace(pack_id: str) -> str:
    """The id namespace a framework pack's rules must carry: '<PREFIX>:'.

    The prefix is derived from the pack id the same way the pre-restructure
    flat prefix was: strip non-alphanumerics, uppercase, take the first
    NS_LEN chars. Example: pack id 'nestjs' -> 'NEST' -> namespace 'NEST:'.
    """
    cleaned = re.sub(r"[^A-Za-z0-9]", "", pack_id or "").upper()
    return f"{cleaned[:NS_LEN]}:"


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

    all_ids = {}  # id -> source path (str), first definition wins for reporting

    def register_ids(ids, source: Path):
        for rid in ids:
            if rid in all_ids:
                violations.append(
                    f"duplicate id {rid!r} in {source} (already defined in {all_ids[rid]})"
                )
            else:
                all_ids[rid] = str(source)

    rule_files = list(md_files(CORE_DIR))

    # --- Core: register ids; every core id MUST be bare (no namespace) ---
    for f in md_files(CORE_DIR):
        core_ids = parse_ids(f)
        register_ids(core_ids, f)
        for rid in core_ids:
            if ":" in rid:
                violations.append(
                    f"core id {rid!r} in {f} is namespaced; core ids MUST be bare"
                )

    # --- Packs: dir exists + non-empty; every id namespaced with the pack id ---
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

        ns = pack_namespace(pack_id)
        for f in pack_md:
            pack_ids = parse_ids(f)
            register_ids(pack_ids, f)
            for rid in pack_ids:
                if not rid.startswith(ns):
                    violations.append(
                        f"pack {pack_id!r}: id {rid!r} in {f} is not namespaced "
                        f"with {ns!r} (derived from pack id {pack_id!r})"
                    )

    # --- Every Refines target resolves to a known id ---
    for source in rule_files:
        for owner_id, target in parse_refines(source):
            if target not in all_ids:
                violations.append(
                    f"{owner_id or '<unknown>'} in {source}: Refines target {target!r} "
                    "does not resolve to a known id"
                )

    # --- Every rule declares a severity from the allowed set ---
    for source in rule_files:
        for rid, sev in parse_severities(source).items():
            if sev is None:
                violations.append(f"{rid} in {source}: missing **Severity:**")
            elif sev.lower() not in ALLOWED_SEVERITIES:
                violations.append(
                    f"{rid} in {source}: invalid severity {sev!r} "
                    f"(allowed: {sorted(ALLOWED_SEVERITIES)})"
                )

    if violations:
        for v in violations:
            print(f"violation: {v}")
        return 1

    print("ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
