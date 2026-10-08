"""Post-heldout provenance hardening around the unchanged Theory260 strategy.

This module does not add planner rules, alter rankings, or claim a fresh
performance evaluation. It owns defensive pin snapshots and the live CLI's
repository-contained output boundary. The frozen core remains unchanged.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import json
from pathlib import Path
from types import MappingProxyType

from theory257_adjudication import ROOT, file_sha, install, json_data
from theory260_search import AtlasConstructiveSearch


class AtlasConstructiveLiveSearch(AtlasConstructiveSearch):
    """Same construction/retrieval strategy, with detached provenance state."""

    def __init__(self, *, current=True):
        super().__init__(current=current)
        self.pins = dict(self.pins)
        self.pins["apoly/theory260_live_search.py"] = file_sha(ROOT / "apoly/theory260_live_search.py")
        self._original_pins = MappingProxyType(dict(self.pins))

    def _verify_original_pins(self):
        if self.pins != self._original_pins:
            raise ValueError("live engine pin state changed from its original snapshot")
        for path, expected in self._original_pins.items():
            if file_sha(ROOT / path) != expected:
                raise ValueError("original pinned source changed: " + path)

    def propose(self, question, *, given=None, goal=None, max_steps=4, limit=4):
        self._verify_original_pins()
        # Core envelopes contain mutable dictionaries. Detach the entire
        # returned object, including pins, without changing any search choice.
        envelope = deepcopy(super().propose(question, given=given, goal=goal,
                                             max_steps=max_steps, limit=limit))
        envelope["live_boundary"] = {
            "implementation": "apoly/theory260_live_search.py",
            "post_heldout_provenance_only_hardening": True,
            "planner_strategy_changed": False,
            "new_performance_evaluation": False,
        }
        return envelope

    def run(self, envelope, candidate, *, reviewer, evidence, checker_budget=4):
        self._verify_original_pins()
        if type(envelope) is not dict or type(envelope.get("source_pins")) is not dict:
            raise ValueError("live execution requires a dictionary envelope with explicit source pins")
        if envelope["source_pins"] != self._original_pins:
            raise ValueError("envelope source pins differ from the original engine snapshot")
        return super().run(envelope, candidate, reviewer=reviewer, evidence=evidence,
                           checker_budget=checker_budget)


def contained_output_path(raw):
    """Return an install-relative output path after resolving existing symlinks.

    Relative paths are based on ROOT. Absolute paths inside ROOT are allowed;
    any '..' component, outside absolute path, directory target, or symlink
    escape is rejected. This is local CLI containment, not a filesystem sandbox
    against concurrent hostile directory replacement.
    """
    if type(raw) is not str or not raw.strip():
        raise ValueError("output must be a nonempty path string")
    supplied = Path(raw)
    if ".." in supplied.parts:
        raise ValueError("output path cannot contain '..'")
    root = ROOT.resolve()
    target = (supplied if supplied.is_absolute() else root / supplied).resolve()
    if not target.is_relative_to(root):
        raise ValueError("output path must remain inside the repository ROOT")
    if target == root or target.is_dir():
        raise ValueError("output path must name a file, not a directory")
    return str(target.relative_to(root))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--question", required=True)
    parser.add_argument("--given", help="JSON list of explicit id/type/value input objects")
    parser.add_argument("--goal")
    parser.add_argument("--parent", action="store_true")
    parser.add_argument("--out", help="output file inside the repository ROOT")
    args = parser.parse_args(argv)
    # Reject unsafe destinations before constructing the live index/cache.
    try:
        output = contained_output_path(args.out) if args.out is not None else None
    except (ValueError, OSError, RuntimeError) as exc:
        parser.error(str(exc))
    given = json.loads(Path(args.given).read_text()) if args.given else []
    engine = AtlasConstructiveLiveSearch(current=not args.parent)
    try:
        result = engine.propose(args.question, given=given, goal=args.goal)
        if output is not None:
            # Recheck the currently resolved path immediately before handing it
            # to the inherited append-only installer.
            output = contained_output_path(output)
            install(output, json_data(result))
            print(output)
        else:
            print(json.dumps(result, indent=2))
    finally:
        engine.close()


if __name__ == "__main__":
    main()
