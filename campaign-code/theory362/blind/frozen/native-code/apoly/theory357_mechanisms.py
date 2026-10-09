"""Pinned portable mechanisms routed through the existing investigation runtime.

This module loads actual TechniqueContract rows, not descriptive construction
receipts.  Its strict and abductive services use ReviewedInterfaces and
MechanismRoleIndex.  No source card is admitted as a native receiver object,
and a proposal or a supplied probe never acquires theorem authority here.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path

from mechanism_discovery import digest, validate_library, validate_state
from mechanism_role_index import MechanismRoleIndex
from theory257_interfaces import ReviewedInterfaces


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_LIBRARIES = (
    "theory257-techniques-v2.json",
    "campaign-code/theory357/mechanisms/reviewed-contracts.json",
)
SCHEMA = "Theory357ReviewedMechanismService-v1"


def _path(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative or Path(relative).is_absolute():
        raise ValueError("mechanism library path must be repository-relative")
    result = (root / relative).resolve()
    if not result.is_relative_to(root.resolve()):
        raise ValueError("mechanism library path escapes the repository")
    return result


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _anchor_path(root: Path, relative: str) -> Path:
    """Read manuscript pins only in the two explicitly authorized mirrors."""
    if relative.startswith("../poly-assist/sources/"):
        allowed = (root.parent / "poly-assist" / "sources").resolve()
    elif relative.startswith("../openai/math/"):
        allowed = (root.parent / "openai" / "math").resolve()
    else:
        return _path(root, relative)
    result = (root / relative).resolve()
    if not result.is_relative_to(allowed):
        raise ValueError("manuscript anchor escapes its read-only mirror")
    return result


def load_contracts(root: Path = ROOT, libraries=DEFAULT_LIBRARIES) -> dict:
    """Verify pinned files and preserve every distinct mechanism per paper.

    A library has the established ``contracts`` list.  Optional ``dependencies``
    are file-hash references.  A source.line narrows anchor validation to the
    selected JSONL occurrence, preventing a neighbouring card from satisfying
    a contract's anchor.  ReviewedInterfaces supplies the native contract and
    source-hash checks after this loader's file/occurrence checks.
    """
    root = Path(root).resolve()
    paths = tuple(libraries)
    if not paths or len(paths) != len(set(paths)):
        raise ValueError("supply distinct nonempty mechanism libraries")
    contracts, pins = [], {}
    for relative in paths:
        path = _path(root, relative)
        packet = json.loads(path.read_text())
        if not isinstance(packet, dict) or not isinstance(packet.get("contracts"), list):
            raise ValueError("library must contain actual TechniqueContract rows")
        if packet.get("automatic_promotions", 0) != 0:
            raise ValueError("automatic promotion forbidden")
        pins[relative] = _sha(path)
        for ref in packet.get("dependencies", ()):
            expected = ref["sha256"]
            if _sha(_path(root, ref["path"])) != expected:
                raise ValueError(f"mechanism dependency hash mismatch: {ref['path']}")
            if ref["path"] in pins and pins[ref["path"]] != expected:
                raise ValueError("conflicting mechanism dependency versions")
            pins[ref["path"]] = expected
        for row in packet["contracts"]:
            if row.get("automatic_promotions", 0) != 0:
                raise ValueError("contract automatic promotion forbidden")
            source = row.get("source", {})
            source_path = _path(root, source.get("path", ""))
            if source.get("line") is not None:
                line = source["line"]
                lines = source_path.read_text().splitlines()
                if type(line) is not int or not 1 <= line <= len(lines):
                    raise ValueError("mechanism source occurrence is absent")
                if source.get("anchor", "") not in lines[line - 1]:
                    raise ValueError("mechanism anchor is absent from pinned occurrence")
            for anchor in row.get("source_anchors", ()):
                manuscript = _anchor_path(root, anchor["path"])
                if _sha(manuscript) != anchor["sha256"]:
                    raise ValueError(f"manuscript source hash mismatch: {anchor['path']}")
                lines = manuscript.read_text().splitlines()
                start, end = anchor["start_line"], anchor["end_line"]
                if type(start) is not int or type(end) is not int or not 1 <= start <= end <= len(lines):
                    raise ValueError("manuscript anchor range absent")
                if anchor["path"] in pins and pins[anchor["path"]] != anchor["sha256"]:
                    raise ValueError("conflicting manuscript source versions")
                pins[anchor["path"]] = anchor["sha256"]
            contracts.append(deepcopy(row))
    audit = validate_library(contracts, root)
    interfaces = ReviewedInterfaces(root, [], contracts)
    for path, version in interfaces.pins.items():
        if path in pins and pins[path] != version:
            raise ValueError("conflicting source and library dependency versions")
        pins[path] = version
    return {"contracts": contracts, "pins": pins, "audit": audit,
            "library_paths": list(paths), "interfaces": interfaces}


class ReviewedMechanismService:
    """An operational common-state service with explicit applicability debt."""

    def __init__(self, root: Path = ROOT, libraries=DEFAULT_LIBRARIES):
        self.root = Path(root).resolve()
        loaded = load_contracts(self.root, libraries)
        self.contracts = loaded["contracts"]
        self.pins = loaded["pins"]
        self.audit = loaded["audit"]
        self.library_paths = loaded["library_paths"]
        self.interfaces = loaded["interfaces"]
        self.index = MechanismRoleIndex(self.contracts)
        self.library_digest = digest({"paths": self.library_paths,
                                      "pins": self.pins,
                                      "contracts": self.contracts})

    def _check(self, state: dict) -> None:
        validate_state(state)
        if digest({"paths": self.library_paths, "pins": self.pins,
                   "contracts": self.contracts}) != self.library_digest:
            raise ValueError("mechanism service registry was mutated")
        for path, expected in self.pins.items():
            if state.get("source_versions", {}).get(path) != expected:
                raise ValueError(f"investigation does not pin mechanism dependency: {path}")
            if _sha(_anchor_path(self.root, path)) != expected:
                raise ValueError(f"mechanism dependency changed: {path}")

    def pin_question(self, state: dict) -> dict:
        """Explicit initialization pinning; never overwrite an old source pin.

        Use only before proposals/probes.  Pinning attaches versions to a
        caller's question and does not hydrate objects, maps or predicates.
        """
        validate_state(state)
        if state.get("events") or state.get("service_reports"):
            raise ValueError("pin questions before proposals or probes")
        result = deepcopy(state)
        for path, version in self.pins.items():
            old = result.setdefault("source_versions", {}).get(path)
            if old is not None and old != version:
                raise ValueError("cannot overwrite an investigation's source pin")
            result["source_versions"][path] = version
        self._check(result)
        return result

    def retrieve(self, state: dict, *, allow_missing: bool = False,
                 limit: int = 64) -> dict:
        """Return role-index pointers, with no one-mechanism-per-paper cap."""
        self._check(state)
        result = self.index.retrieve(state, allow_missing=allow_missing, limit=limit)
        result["contracts"] = [deepcopy(self.index.contracts[cid])
                               for cid in result["contract_ids"]]
        result["library_digest"] = self.library_digest
        result["automatic_promotions"] = 0
        return result

    def run(self, state: dict, *, round_id: str, allow_missing: bool = False,
            limit: int = 8, index_limit: int = 64) -> dict:
        self._check(state)
        result = self.interfaces.run(state, round_id=round_id, limit=limit,
                                     index_limit=index_limit,
                                     allow_missing=allow_missing)
        result["schema"] = SCHEMA
        result["library_digest"] = self.library_digest
        result["library_audit"] = deepcopy(self.audit)
        result["mechanism_guard"] = "no source-card native casts; proposal authority only"
        return result

    def feedback(self, first: dict, event: dict, *, round_id: str) -> dict:
        if first.get("library_digest") != self.library_digest:
            raise ValueError("feedback mechanism library differs from the frozen round")
        self._check(first["state"])
        if any(path in self.pins and version != self.pins[path]
               for path, version in event.get("source_version_updates", {}).items()):
            raise ValueError("feedback cannot replace a pinned mechanism dependency")
        result = self.interfaces.feedback(first, event, round_id=round_id)
        result["schema"] = SCHEMA
        result["library_digest"] = self.library_digest
        result["library_audit"] = deepcopy(self.audit)
        return result


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--library", action="append")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("audit")
    for command in ("pin", "retrieve", "run"):
        sub = commands.add_parser(command)
        sub.add_argument("--state", type=Path, required=True)
        if command != "pin":
            sub.add_argument("--abductive", action="store_true")
            sub.add_argument("--limit", type=int, default=8)
        if command == "run":
            sub.add_argument("--round-id", required=True)
            sub.add_argument("--index-limit", type=int, default=64)
    sub = commands.add_parser("feedback")
    sub.add_argument("--first", type=Path, required=True)
    sub.add_argument("--event", type=Path, required=True)
    sub.add_argument("--round-id", required=True)
    args = parser.parse_args(argv)
    service = ReviewedMechanismService(args.root, args.library or DEFAULT_LIBRARIES)
    if args.command == "audit":
        result = {"schema": SCHEMA, "audit": service.audit, "pins": service.pins,
                  "library_digest": service.library_digest, "automatic_promotions": 0}
    elif args.command == "feedback":
        result = service.feedback(json.loads(args.first.read_text()),
                                  json.loads(args.event.read_text()), round_id=args.round_id)
    else:
        state = json.loads(args.state.read_text())
        if args.command == "pin":
            result = service.pin_question(state)
        elif args.command == "retrieve":
            result = service.retrieve(state, allow_missing=args.abductive, limit=args.limit)
        else:
            result = service.run(state, round_id=args.round_id,
                                 allow_missing=args.abductive, limit=args.limit,
                                 index_limit=args.index_limit)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
