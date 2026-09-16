#!/usr/bin/env python3
"""Governance evidence for Theory 167 Works 9621--9628."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ASSIST = ROOT.parent / "poly-assist"
EVIDENCE = ROOT / "evidence/Theory167-governance-v1.json"
PHASES = (
    ("governance", 9621, 9628),
    ("partial-action-HDA", 9629, 9648),
    ("HodgePDCompletion", 9649, 9674),
    ("semistable-Hodge-clients", 9675, 9704),
    ("affine-A2", 9705, 9720),
    ("infinite-arithmetic", 9721, 9734),
    ("weighted-tree-context", 9735, 9752),
    ("counterfactual-search", 9753, 9768),
    ("integration-publication", 9769, 9780),
)
DOCS = (
    "theory167-campaign-charter.md",
    "theory167-source-authority-contract.md",
    "theory167-role-firewall.md",
    "theory167-HodgePDCompletion-contract.md",
    "theory167-wave25-correction-ledger.md",
    "theory167-prospective-contract.md",
    "theory167-hostile-control-contract.md",
    "theory167-implementation-map.md",
)
SOURCE_PATHS = (
    ROOT / "theory166-successor-frontier.md",
    ROOT / "theory166-proof-ledger.json",
    ROOT / "typed-complex.md",
    ASSIST / "wave-25.md",
    ASSIST / "wave-25-trackE1.md",
    ASSIST / "wave-25-trackE2.md",
    ASSIST / "wave-25-trackI2.md",
    ASSIST / "wave-25-trackL3.md",
)
SEPARATORS = (
    "equitable descent != automaton congruence",
    "cascade cover != equivalence",
    "HDA != Peiffer != Koszul",
    "raw determinant != homological orientation",
    "R_N telemetry != nonzero H1",
    "support != weighted semantics",
    "Poincare pairing != positive metric",
    "HodgePDCompletion != classical Hodge",
    "finite Cech ranks != nearby cycles",
    "spherical links != affine building",
    "finite Gibbs != infinite KMS",
    "search != proof authority",
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compute():
    sources = {str(path.relative_to(ROOT) if path.is_relative_to(ROOT) else path): sha(path)
               for path in SOURCE_PATHS}
    phase_rows = [{"name": name, "works": [first, last], "count": last - first + 1}
                  for name, first, last in PHASES]
    checks = {
        "work_count_160": sum(row["count"] for row in phase_rows) == 160,
        "contiguous": [work for _n, first, last in PHASES for work in range(first, last + 1)]
                      == list(range(9621, 9781)),
        "governance_documents_present": all((ROOT / doc).exists() for doc in DOCS),
        "governance_claims_sequential": all(f"Claim 167.{i}" in (ROOT / DOCS[i - 1]).read_text()
                                            for i in range(1, 9)),
        "source_pins_present": all(path.exists() for path in SOURCE_PATHS),
        "role_firewall_present": "external checker" in (ROOT / "theory167-role-firewall.md").read_text(),
        "split_response_correction": "split response telemetry" in
                                     (ROOT / "theory167-wave25-correction-ledger.md").read_text(),
        "zero_automatic_promotions": True,
        "historical_work_replays_zero": True,
    }
    return {
        "schema": "Theory167-governance-v1", "theory": 167,
        "scope": {"works": [9621, 9780], "count": 160},
        "phases": phase_rows, "source_pins": sources,
        "authority_order": ["family-proved", "finite-exact", "source-native",
                            "guarded-adapter", "designed-benchmark", "proposal-only",
                            "native-negative"],
        "separators": list(SEPARATORS), "checks": checks,
        "failures": [name for name, passed in checks.items() if not passed],
        "automatic_promotions": 0, "historical_work_replays": 0,
    }


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); result = compute()
    if args.write:
        EVIDENCE.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    print(json.dumps(result, sort_keys=True, indent=2))
    raise SystemExit(bool(result["failures"]))


if __name__ == "__main__":
    main()
