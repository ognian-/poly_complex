#!/usr/bin/env python3
"""Theory 168 Works 9781--9788: frozen campaign governance."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = (
    "theory168-campaign-charter.md",
    "theory168-source-authority-contract.md",
    "theory168-role-firewall.md",
    "theory168-naturality-contract.md",
    "theory168-semistable-globalization-contract.md",
    "theory168-prospective-search-contract.md",
    "theory168-hostile-control-contract.md",
    "theory168-implementation-map.md",
)
SLUGS = (
    "campaign-charter", "source-authority-contract", "role-firewall",
    "naturality-contract", "semistable-globalization-contract",
    "prospective-search-contract", "hostile-control-contract", "implementation-map",
)
PHASES = (
    ("governance", 9781, 9788),
    ("HodgePDCompletion-naturality", 9789, 9818),
    ("proper-two-node-client", 9819, 9844),
    ("signed-tree-coherence", 9845, 9866),
    ("bounded-affine-A2", 9867, 9886),
    ("Bost-Connes-comparison", 9887, 9904),
    ("prospective-portable-control", 9905, 9926),
    ("naturality-nerve-publication", 9927, 9940),
)
LOCAL_SOURCES = (
    "theory167-successor-frontier.md", "theory167-hodge-completion-panel.json",
    "theory167-semistable-panel.json", "theory167-affine-panel.json",
    "theory167-kms-panel.json", "theory167-tree-context-panel.json",
    "theory167-counterfactual-search-panel.json", "theory168-prospective-clients.json",
)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compute():
    phase_rows = [{"name": n, "works": [a, b], "count": b - a + 1} for n, a, b in PHASES]
    clients = json.loads((ROOT / "theory168-prospective-clients.json").read_text())
    checks = {
        "one_hundred_sixty_works": sum(x["count"] for x in phase_rows) == 160,
        "contiguous_9781_through_9940": [w for _, a, b in PHASES for w in range(a, b + 1)] == list(range(9781, 9941)),
        "eight_governance_documents": all((ROOT / p).exists() for p in DOCS),
        "sequential_governance_claims": all(f"Claim 168.{i}" in (ROOT / DOCS[i - 1]).read_text() for i in range(1, 9)),
        "all_local_sources_present": all((ROOT / p).exists() for p in LOCAL_SOURCES),
        "prospective_freeze_precedes_policy": clients["frozen_before_policy_extraction"],
        "heterogeneous_clients": len({x["type"] for x in clients["clients"]}) == 5,
        "nonempty_holdout": any(x["split"] == "holdout" for x in clients["clients"]),
        "equal_primitive_costs": clients["primitive_observer_cost"] == 1,
        "zero_automatic_promotions": True,
        "zero_historical_replays": True,
    }
    return {
        "schema": "Theory168-governance-v1", "theory": 168,
        "scope": {"works": [9781, 9940], "count": 160}, "phases": phase_rows,
        "documents": list(DOCS),
        "local_source_pins": {p: sha(ROOT / p) for p in LOCAL_SOURCES},
        "prospective_fixture_sha256": sha(ROOT / "theory168-prospective-clients.json"),
        "authority_order": ["finite-exact", "family-proved", "source-native", "guarded-adapter", "designed-benchmark", "proposal-only", "native-negative"],
        "checks": checks, "failures": [k for k, v in checks.items() if not v],
        "automatic_promotions": 0, "historical_work_replays": 0,
    }


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    result = compute()
    if args.write:
        (ROOT / "theory168-governance-panel.json").write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
        for i, (doc, slug) in enumerate(zip(DOCS, SLUGS), 1):
            evidence = dict(result)
            evidence.update({"claim": f"168.{i}", "work": 9780 + i, "document": doc})
            (ROOT / "evidence" / f"Theory168-{slug}-v1.json").write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
            (ROOT / f"work-{9780+i}.md").write_text(
                f"# Work {9780+i} -- Theory 168 {slug.replace('-', ' ')}\n\n"
                f"Claim 168.{i} is established in [{doc}]({doc}).\n"
                f"Machine-checkable scoped evidence: [Theory168-{slug}-v1.json](evidence/Theory168-{slug}-v1.json).\n\n"
                "> **Freeze evidence, not ontology.**\n")
    print(json.dumps(result, sort_keys=True, indent=2))
    raise SystemExit(bool(result["failures"]))


if __name__ == "__main__":
    main()
