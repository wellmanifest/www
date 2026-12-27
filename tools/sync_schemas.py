#!/usr/bin/env python3
"""Publish the JSON Schemas of other wellmanifest repositories at their `$id` address.

Every file is a byte-for-byte copy from a committed revision. `schemas/index.json`
records its source. Edit a schema in its own repository, never here.

  sync_schemas.py --check                      verify the published files (offline)
  sync_schemas.py --update --source-root DIR   copy from DIR/<repository> at origin/main
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "schemas/index.json"
HOST = "https://wellmanifest.com/"
# Public repositories only: everything listed here becomes a public page.
# `new-project` is last because it vendors schemas of other repositories. `wellman` only
# bundles copies that can lag behind their owner, so it is not listed.
REPOSITORIES = (
    "anonym", "atlas-agent", "authority-lifecycle", "autonomy", "cache", "code-dsl",
    "complementarity", "conversation-atlas", "data-plane", "dsl", "gui", "hostguard", "how-to-use-subactor", "legal-lifecycle", "llm", "llm-account-tool",
    "loop", "merge", "nl-api-llm", "nl-uri-dsl-llm", "nohardcode", "oql", "pcb", "performance",
    "polycell", "portal", "priority", "product-lifecycle", "project-ssot", "repair-lifecycle",
    "report", "sch", "semver", "session-recovery", "sorust", "ssot", "streamline", "test-poa",
    "ticket-lifecycle", "triz", "twin-lifecycle", "uriprocess", "validation-attestation",
    "webpage", "new-project",
)
# Top-level folders that hold nothing but published schemas (`schemas` also has site files).
FOLDERS = ("schemas", "new-project", "uriprocess", "llm", "anonym", "oql")
# Installed governance files and bundled copies are published from their owner.
COPIES = re.compile(r"(^|/)(\.governance|_bundled)/")
ROUTE = re.compile(rf"({'|'.join(FOLDERS)})(/[A-Za-z0-9][A-Za-z0-9._-]*)+")


def route_of(schema_id: str) -> str:
    route = schema_id[len(HOST):] if schema_id.startswith(HOST) else ""
    if not ROUTE.fullmatch(route) or route == "schemas/index.json":
        raise ValueError(f"unsupported schema address: {schema_id!r}")
    return route


def git(repository: Path, *args: str) -> bytes:
    return subprocess.run(["git", "-C", str(repository), *args], check=True, stdout=subprocess.PIPE).stdout


def collect(source_root: Path) -> tuple[list[dict], dict[str, bytes]]:
    entries, contents = [], {}
    for name in REPOSITORIES:
        repository = source_root / name
        revision = git(repository, "rev-parse", "origin/main").decode().strip()
        for path in git(repository, "ls-tree", "-r", "--name-only", revision).decode().splitlines():
            if not path.endswith(".json") or COPIES.search(path):
                continue
            content = git(repository, "show", f"{revision}:{path}")
            if HOST.encode() not in content:
                continue
            document = json.loads(content)
            schema_id = document.get("$id") if isinstance(document, dict) else None
            if not isinstance(schema_id, str) or not schema_id.startswith(HOST):
                continue
            route = route_of(schema_id)
            if route in contents:
                if contents[route] == content:
                    continue  # a vendored copy; the first repository owns the address
                raise ValueError(f"two different sources for {schema_id}")
            contents[route] = content
            entries.append({
                "id": schema_id,
                "path": route,
                "repository": f"wellmanifest/{name}",
                "revision": revision,
                "sourcePath": path,
                "sha256": hashlib.sha256(content).hexdigest(),
            })
    return sorted(entries, key=lambda entry: entry["id"]), contents


def load_index() -> list[dict]:
    return json.loads(INDEX.read_text(encoding="utf-8"))["schemas"] if INDEX.is_file() else []


def update(source_root: Path) -> None:
    entries, contents = collect(source_root)
    known = {entry["id"]: entry["sha256"] for entry in load_index()}
    removed = sorted(set(known) - {entry["id"] for entry in entries})
    if removed:
        # A published address is a promise to its readers.
        raise ValueError("published schemas disappeared from their source: " + ", ".join(removed))
    for entry in entries:
        if known.get(entry["id"], entry["sha256"]) != entry["sha256"]:
            print(f"CHANGED {entry['id']}")
        target = ROOT / entry["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(contents[entry["path"]])
    document = {"schema": "wellmanifest.www/schema-index/v1", "schemas": entries}
    INDEX.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")


def problems() -> list[str]:
    found = []
    entries = load_index()
    if not entries:
        return ["schemas/index.json lists no schemas"]
    if len({entry["id"] for entry in entries}) != len(entries):
        found.append("schemas/index.json lists an address twice")
    for entry in entries:
        path = ROOT / entry["path"]
        if entry["path"] != route_of(entry["id"]):
            found.append(f"{entry['path']}: the path does not match {entry['id']}")
        elif not path.is_file():
            found.append(f"{entry['path']}: missing")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != entry["sha256"]:
            found.append(f"{entry['path']}: differs from its source")
        elif json.loads(path.read_bytes()).get("$id") != entry["id"]:
            found.append(f"{entry['path']}: $id is not {entry['id']}")
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--update", action="store_true")
    parser.add_argument("--source-root", type=Path)
    args = parser.parse_args()
    if args.update:
        if args.source_root is None:
            parser.error("--update needs --source-root")
        update(args.source_root)
    found = problems()
    for problem in found:
        print(problem, file=sys.stderr)
    if not found:
        print(f"OK: {len(load_index())} schemas")
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main())
