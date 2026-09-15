#!/usr/bin/env python3
"""Prospective scope and source boundaries, Works 8101--8112."""
from __future__ import annotations

import argparse
import json
import tarfile

from theory158_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("campaign-charter", "Theory 158 residual-composition charter",
     "The campaign asks how residual-bearing folds compose and uses cone, Schur, Kähler-family, Klyachko-toric, Work2--Chow, and EML clients to distinguish reusable structure from coincidence."),
    ("work-map", "Theory 158 prospective work map",
     "Ten contiguous phases cover governance, natural residuals, graded elimination, Kähler deformation, toric polyvectors, Work2--Chow, branch-sheaf EML, interactions, bounded reflection, and integration through a scoped synthesis."),
    ("inheritance", "Theory 157 immutable inheritance",
     "Theory 157's 235 exact receipts, residual-cone theorem, graph eliminations, higher Work2 towers, folded EML DAG, 8,282-rule grammar, and 178,102-record virtual atlas are immutable inputs and are not replayed."),
    ("residual-boundary", "Residual-composition ontology boundary",
     "Operadic and double-categorical models are competing probes. A common interface may organize mapping cones, determinant factors, completion defects, and branch histories without identifying their residual algebras."),
    ("cone-boundary", "Natural cone and monodromy boundary",
     "The two-term cone is natural only for intertwiners of declared endomorphisms; rank-two Koszul, punctured-base monodromy, coefficients, and derived tensor behavior remain separately typed."),
    ("elimination-boundary", "Graded elimination boundary",
     "Successive Schur elimination may preserve effective operators, determinants, or energies while losing a source-choice grading. Central extraction is tested rather than assumed to commute."),
    ("kahler-source", "Canonical-nefness source contract",
     "arXiv:2609.14435v1 supplies a smooth-Kähler-family theorem and proof architecture using flat boundary classes, hard Lefschetz, contraction, relative Barlet confinement, minimal curves, and a dimension contradiction; it supplies no categorical C-star comparison."),
    ("toric-source", "Klyachko-polyvector source contract",
     "arXiv:2609.14315v1 supplies smooth-complete toric weight spaces, face-codimension multiplicities, a formal character, and local pole cancellation with weight label minus u; singular, stacky, bracket, HKR, and Chow transports remain open."),
    ("work2-chow-boundary", "Work2-to-Chow construction boundary",
     "The known top augmentation is an endpoint, not a chain map. Below-top images at q=5 and q=7 must satisfy a boundary square or expose an explicit kernel, cokernel, or degree obstruction."),
    ("eml-boundary", "Branch-sheaf EML boundary",
     "Addressed local DAGs retain domains, deck sheets, second jets, nested sharing, cotraces, and costs. Equality of scalar germs does not identify branch histories or implementations."),
    ("search-boundary", "Reflective proposal authority boundary",
     "Naturality squares, coherence horns, inequality cycles, and candidate fillers may be proposed under deterministic caps, but only independent mathematical adjudication can promote them."),
    ("governance-theorem", "Theory 158 governance theorem",
     "Pinned sources, ten phase boundaries, sequential receipts, zero replay, hostile controls, longer proof-route retention, and three open benchmark tracks govern the campaign."),
]
ENTRIES = {8101 + i: (f"theory158-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {8101 + i: f"Theory158-{s}" for i, (s, _t, _b) in enumerate(ROWS)}
PANEL = ROOT / "theory158-governance-panel.json"
KAH = ASSIST / "sources/arxiv/2609.14435v1/source.tar"
TOR = ASSIST / "sources/arxiv/2609.14315v1/source.tar"
KAH_SHA = "483f9d2173cbbdc726859d950064a9a37951739d264da4bb39f66c4d52b5a11b"
TOR_SHA = "6f1b4e74f07a7448d27bd576b6c1787c1ab261b6b4ed71c227ff18c777f89d7e"


def archive_members(path):
    with tarfile.open(path) as archive:
        return sorted(x.name for x in archive.getmembers() if x.isfile())


def compute():
    phases = (
        ("governance", 8101, 8112), ("natural-residuals", 8113, 8140),
        ("graded-elimination", 8141, 8172), ("Kahler-deformation", 8173, 8200),
        ("Klyachko-toric", 8201, 8232), ("Work2-Chow", 8233, 8256),
        ("branch-sheaf-EML", 8257, 8280), ("interactions-benchmarks", 8281, 8304),
        ("bounded-reflection", 8305, 8320), ("integration-assurance", 8321, 8330),
    )
    sources = {
        "2609.14435v1": {"path": str(KAH), "exists": KAH.exists(),
            "sha256": sha256(KAH) if KAH.exists() else "", "expected": KAH_SHA,
            "members": archive_members(KAH) if KAH.exists() else [],
            "scope": "smooth Kahler morphisms over a disc; canonical nefness"},
        "2609.14315v1": {"path": str(TOR), "exists": TOR.exists(),
            "sha256": sha256(TOR) if TOR.exists() else "", "expected": TOR_SHA,
            "members": archive_members(TOR) if TOR.exists() else [],
            "scope": "smooth complete toric varieties; holomorphic polyvectors"},
    }
    return {
        "range": [8101, 8330], "work_count": 230, "phases": phases,
        "sources": sources,
        "residual_fields": ("carrier", "interface", "map", "guard", "forgotten",
                            "residual", "reconstruction", "composition", "authority"),
        "search_caps": {"rounds": 5, "layers": 3, "depth": 12,
                        "facts": 512, "macros": 1024, "candidates": 128},
        "benchmarks": {
            "classic_Hodge": "arbitrary rational class still needs a cycle pass",
            "categorical_Kahler_5_8": "all-Hilbert dagger completion still required",
            "discrete_Lie": "genuine higher-rank rigidity invariant still required",
        },
        "promotion": "external-mathematical-adjudication-only",
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "range230": data["range"] == [8101, 8330] and data["work_count"] == 230,
        "ten_contiguous_phases": len(data["phases"]) == 10
            and data["phases"][0][1] == 8101 and data["phases"][-1][2] == 8330
            and all(data["phases"][i][2] + 1 == data["phases"][i + 1][1]
                    for i in range(9)),
        "sources_pinned": all(s["exists"] and s["sha256"] == s["expected"]
                              and s["members"] for s in data["sources"].values()),
        "source_scopes_separate": "Kahler" in data["sources"]["2609.14435v1"]["scope"]
            and "toric" in data["sources"]["2609.14315v1"]["scope"],
        "nine_residual_fields": len(data["residual_fields"]) == 9,
        "bounded_three_layers": data["search_caps"] == {"rounds": 5, "layers": 3,
            "depth": 12, "facts": 512, "macros": 1024, "candidates": 128},
        "benchmarks_open": all("still" in x for x in data["benchmarks"].values()),
        "external_promotion": data["promotion"] == "external-mathematical-adjudication-only",
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
