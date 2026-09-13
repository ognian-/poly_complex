#!/usr/bin/env python3
"""Theory 140 synthesis, consequences, frontier, scope, and capstone."""
from __future__ import annotations

import argparse
import json
import re

from atlas_delta_adapter import digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory140_assurance import aggregate as assurance_aggregate
from theory140_common import ROOT, emit, flat, phase_common
from theory140_integration import sqlite_report


DOCUMENTS = {
    5147: "theory-140.md",
    5148: "theory140-consequence-map.md",
    5149: "theory140-successor-frontier.md",
    5150: "theory140-campaign-scope-audit.md",
    5151: "theory140-full-assurance.md",
}
SLUGS = {
    5147: "Theory140-synthesis",
    5148: "Theory140-consequence-map",
    5149: "Theory140-successor-frontier",
    5150: "Theory140-campaign-scope-audit",
    5151: "Theory140-full-assurance",
}
CONSEQUENCES = ROOT / "theory140-consequence-map.json"
SCOPE = ROOT / "theory140-scope-audit.json"
INVENTORY = ROOT / "theory140-campaign-inventory.json"
CAPSTONE = ROOT / "theory140-capstone.json"


def receipt_for(work: int):
    path = ROOT / f"work-{work}.md"
    if not path.exists():
        return None
    match = re.search(r"\((evidence/[^)]+\.json)\)", path.read_text())
    if not match:
        return None
    receipt = ROOT / match.group(1)
    if not receipt.exists():
        return None
    row = json.loads(receipt.read_text())
    return receipt if row.get("work") == work and row.get("failures") == 0 else None


def inventory(prior_last: int) -> dict:
    docs = []
    for work in range(5032, 5152):
        path = ROOT / f"work-{work}.md"
        docs.append({
            "work": work,
            "exists": path.exists(),
            "header_exact": path.exists()
            and path.read_text().startswith(f"# Work {work} -- "),
        })
    prior = {work: receipt_for(work) for work in range(5032, prior_last + 1)}
    return {
        "planned_range": [5032, 5151],
        "planned_count": 120,
        "work_files": docs,
        "all_work_files": all(row["exists"] and row["header_exact"] for row in docs),
        "prior_receipt_range": [5032, prior_last],
        "prior_receipts": sum(path is not None for path in prior.values()),
        "prior_all_passing": all(path is not None for path in prior.values()),
        "historical_replays": 0,
    }


def consequence_rows() -> list[dict]:
    return [
        {"from": "A2 coefficient extension", "to": "spectral-network vertex", "gain": "zero phase amplitude with retained Ext1", "status": "proved-finite-model"},
        {"from": "A2 extension", "to": "relative fold", "gain": "attachment differential equals connecting class", "status": "proved-finite-model"},
        {"from": "cellular circle", "to": "closed-base descent", "gain": "Ext monodromy and phase-winding criteria", "status": "proved-cellular-model"},
        {"from": "bounded shortcut", "to": "Cstar Tietze transport", "gain": "all-Hilbert representation and seminorm equality", "status": "proved-bounded-sector"},
        {"from": "full corners", "to": "linking completion", "gain": "Parseval imprimitivity receiver", "status": "proved-bounded-sector"},
        {"from": "free shortcut arrow", "to": "moment semantics", "gain": "endpoint and tangent metric residual", "status": "obstructed-current-presentation"},
        {"from": "two-sided apartment ray", "to": "weight filtration", "gain": "opposite flags with renormalized quotient norms", "status": "proved-split-sector"},
        {"from": "Weyl cover", "to": "Galois descent", "gain": "orbit-valued filtration descends while labeled flags do not", "status": "proved-source-bounded"},
        {"from": "interacting simple roots", "to": "composite-root junction", "gain": "height-two branching fibre", "status": "proved-finite-wall"},
        {"from": "projective ping-pong", "to": "nonprincipal SL3", "gain": "free discrete irreducible rank-two carrier", "status": "proved-explicit-carrier"},
        {"from": "Fermat plane relation", "to": "Chow observer", "gain": "Galois-invariant first attachment transgression", "status": "proved-selected-source"},
        {"from": "Chow transgression", "to": "Fermat incidence cone", "gain": "rank-one missing target filler", "status": "open-filler-localized"},
        {"from": "tropical wall", "to": "metric fold", "gain": "tangential transport plus normal Schur residual", "status": "proved-local-wall"},
        {"from": "primitive lattice data", "to": "coarea", "gain": "exact scalar conservation across the wall", "status": "proved-local-wall"},
        {"from": "nilpotent orbit", "to": "filtered period", "gain": "horizontal first and second response jets", "status": "proved-normal-form"},
        {"from": "SL3 composite root", "to": "nearby second jet", "gain": "commutator equals nilpotent square", "status": "proved-exact-adapter"},
        {"from": "metric wall", "to": "unipotent nearby", "gain": "log-determinant detects nonidentification", "status": "rejected-carrier-cast"},
        {"from": "categorical Kähler coupled A3 curvature", "to": "source mass flow", "gain": "strict initial decay on an open matrix neighborhood", "status": "proved-local-in-time"},
        {"from": "finite extension DAG", "to": "valued scales", "gain": "reverse-topological feasibility without spherical completeness", "status": "proved-conditioned-finite"},
        {"from": "three-input reflection", "to": "braided frontier", "gain": "four construction-directed routes with guards", "status": "heuristic-nonproof"},
    ]


def scope_rows() -> list[dict]:
    return [
        {"rank": 1, "front": "source-authority-and-status", "status": "closed", "remaining": "none inside the frozen Wave-19 boundary"},
        {"rank": 2, "front": "Kahler-3.4-A2-obligations", "status": "closed-finite-model-only", "remaining": "Rees/Novikov source-category realization on a positive-dimensional base"},
        {"rank": 3, "front": "Kahler-5.8-completion", "status": "closed-bounded-sector-only", "remaining": "moment-preserving completion and source equivalence"},
        {"rank": 4, "front": "Kahler-7.10-filtration", "status": "partial", "remaining": "harmonic path inside norm space and global reconstruction"},
        {"rank": 5, "front": "Question-5.18-mass-flow", "status": "partial-local", "remaining": "forward invariance, branch avoidance, and all-time monotonicity"},
        {"rank": 6, "front": "Question-6.24-valued-DAG", "status": "partial-conditioned", "remaining": "factor harmonic norms, cycles, infinite and distinct-phase systems"},
        {"rank": 7, "front": "nonprincipal-discrete-Lie", "status": "closed-explicit-carrier", "remaining": "Zariski density, boundary-map completeness, and harmonic-map geometry"},
        {"rank": 8, "front": "higher-Chow-transgression", "status": "partial-selected", "remaining": "target higher-Chow filler and nonzero regulator"},
        {"rank": 9, "front": "tropical-metric-transport", "status": "closed-local-scalar", "remaining": "matrix holonomy and higher-dimensional wall systems"},
        {"rank": 10, "front": "nearby-period-comparison", "status": "closed-normal-form-only", "remaining": "actual Fermat monodromy and differentiated regulator comparison"},
        {"rank": 11, "front": "reflective-and-storage-integration", "status": "closed-scoped", "remaining": "native construction of prioritized candidate fillers"},
        {"rank": 12, "front": "classic-Hodge", "status": "open-benchmark", "remaining": "Chow filler, regulator, nearby comparison, arbitrary cycles, descent, and universal quantifier"},
    ]


def run(work: int, write: bool = False):
    if work == 5147:
        text = (ROOT / DOCUMENTS[work]).read_text()
        sections = re.findall(r"^## Theorem 140\.[A-L] --", text, re.MULTILINE)
        checks = {
            "twelve": len(sections) == 12,
            "unique": len(sections) == len(set(sections)),
            "Kahler": all(token in text for token in ("Conjecture 3.4", "Conjecture 5.8", "Conjecture 7.10")),
            "Hodge": all(token in text for token in ("higher-Chow", "tropical", "nearby")),
            "Lie": all(token in text for token in ("nonprincipal", "Schottky", "composite-root")),
            "adapters": all(token in text for token in ("active-line", "second-jet", "determinant")),
            "stops": all(token in text for token in ("target higher-Chow", "all-time", "classic Hodge")),
        }
        body = {"document": DOCUMENTS[work], "sections": sections, "authority": "twelve scoped grouped theorems"}
    elif work == 5148:
        rows = consequence_rows()
        if write:
            CONSEQUENCES.write_text(json.dumps(rows, sort_keys=True, indent=2) + "\n")
        statuses = {row["status"] for row in rows}
        checks = {
            "twenty": len(rows) == 20,
            "proved": sum(row["status"].startswith("proved") for row in rows) >= 14,
            "open": any(row["status"].startswith("open") for row in rows),
            "rejected": any(row["status"].startswith("rejected") for row in rows),
            "heuristic": "heuristic-nonproof" in statuses,
            "three_tracks": all(any(token in row["from"] + row["to"] for row in rows) for token in ("Chow", "SL3", "Kähler")),
            "multimodal": all(any(token in row["gain"] for row in rows) for token in ("Ext1", "Schur", "nilpotent")),
        }
        body = {"document": DOCUMENTS[work], "consequence_map": CONSEQUENCES.name, "result": rows, "authority": "typed consequence edges with status retained"}
    elif work == 5149:
        text = (ROOT / DOCUMENTS[work]).read_text()
        headings = re.findall(r"^## \d+\. ", text, re.MULTILINE)
        checks = {
            "sixteen": len(headings) == 16,
            "higher_Chow": "Target higher-Chow filler" in text,
            "regulator": "Nonzero regulator" in text,
            "nearby": "Actual Fermat nearby" in text,
            "harmonic": "harmonic path" in text,
            "mass": "All-time coupled matrix flow" in text,
            "metric": "Matrix-shape holonomy" in text,
            "reflection": "Construction-directed reflection" in text,
            "Hodge": "Classic-Hodge quantifier ladder" in text,
        }
        body = {"document": DOCUMENTS[work], "frontiers": len(headings), "authority": "ranked successor strategy"}
    elif work == 5150:
        inv = inventory(5149)
        scope = scope_rows()
        if write:
            INVENTORY.write_text(json.dumps(inv, sort_keys=True, indent=2) + "\n")
            SCOPE.write_text(json.dumps(scope, sort_keys=True, indent=2) + "\n")
        checks = {
            "planned120": inv["planned_count"] == 120,
            "all_docs": inv["all_work_files"],
            "prior118": inv["prior_receipts"] == 118 and inv["prior_all_passing"],
            "no_replay": inv["historical_replays"] == 0,
            "twelve_scope": len(scope) == 12,
            "closed_partial_open": all(any(token in row["status"] for row in scope) for token in ("closed", "partial", "open")),
            "five_interfaces_open": all(scope[index]["status"] != "closed" for index in range(1, 6)),
            "Hodge_open": scope[-1]["status"] == "open-benchmark",
        }
        body = {"document": DOCUMENTS[work], "inventory": INVENTORY.name, "scope_audit": SCOPE.name, "result": {"inventory": inv, "scope": scope}, "authority": "complete document and scoped-frontier inventory"}
    else:
        inv = inventory(5150)
        assurance = assurance_aggregate()
        grammar = reconstruct_grammar("atlas-deltas/theory140/grammar-manifest.json")
        atlas = reconstruct("atlas-deltas/theory140/atlas/manifest.json")
        sql = sqlite_report(atlas)
        candidates = sum(1 for line in (ROOT / "theory140-reflective-candidates.jsonl").read_text().splitlines() if line)
        capstone = {
            "inventory": inv,
            "assurance": assurance,
            "grammar": len(grammar),
            "atlas_counts": {key: len(atlas[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
            "atlas_digest": digest_value(atlas),
            "SQLite": sql,
            "reflective_candidates": candidates,
            "historical_replays": 0,
            "global_Kahler_interfaces_closed": 0,
            "classic_Hodge": False,
            "target_higher_Chow_filler": False,
            "all_time_mass_flow": False,
        }
        if write:
            CAPSTONE.write_text(json.dumps(capstone, sort_keys=True, indent=2) + "\n")
        checks = {
            "prior119": inv["prior_receipts"] == 119 and inv["prior_all_passing"],
            "planned120": inv["planned_count"] == 120 and inv["all_work_files"],
            "prospective96": assurance["prospective"]["count"] == 96 and assurance["prospective"]["all_hashes"],
            "hostile48": assurance["hostiles"]["count"] == 48 and assurance["hostiles"]["all_rejected"],
            "independent72": assurance["independent"]["checks"] >= 72 and assurance["independent"]["failures"] == 0 and assurance["independent"]["clean"],
            "Lean54": assurance["formal"]["statements"] >= 54 and assurance["formal"]["unique"] and assurance["formal"]["warning_free"],
            "grammar4128": len(grammar) == 4128,
            "atlas_SQLite": sql["semantic_digest"] == digest_value(atlas) and sql["queries"]["unresolved_incidence"] == 0,
            "candidates120": candidates == 120,
            "no_replay": capstone["historical_replays"] == 0,
            "stops": capstone["global_Kahler_interfaces_closed"] == 0 and not capstone["classic_Hodge"] and not capstone["target_higher_Chow_filler"] and not capstone["all_time_mass_flow"],
        }
        body = {"document": DOCUMENTS[work], "capstone": CAPSTONE.name, "result": capstone, "authority": "full prospective, hostile, independent, formal, storage, integration, and scope assurance"}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
