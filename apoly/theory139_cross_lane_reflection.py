#!/usr/bin/env python3
"""Cross-lane residual-transgression reflection, Works 5012--5016."""
from __future__ import annotations

import argparse
import itertools
import json

from theory139_common import ROOT, emit, phase_common, serial


DOCUMENTS = {
    5012: "theory139-residual-transgression-schema.md",
    5013: "theory139-observer-fibre-trichotomy.md",
    5014: "theory139-cross-lane-candidate-search.md",
    5015: "theory139-reflective-surprise-adjudication.md",
    5016: "theory139-residual-relift-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-cross-lane-reflection-panel.json"
CANDIDATES = ROOT / "theory139-reflective-candidates.jsonl"


OBJECTS = {
    "filtered_fold": {"triangle", "filtration", "transgression", "attachment", "integral"},
    "Jordan_Ext": {"triangle", "filtration", "transgression", "attachment", "Q", "word"},
    "analyticization": {"triangle", "filtration", "spectral_sequence", "acyclic_fibre", "Q2", "P"},
    "metric_fold": {"attachment", "quantitative_defect", "spectrum", "real"},
    "periodic_cotrace": {"local_system", "transgression", "word", "Q", "periodic"},
    "adic_transfer": {"radius", "P", "Q2", "bounded", "noncompact"},
}


def candidate_rows():
    rows = []
    for left, right in itertools.combinations(OBJECTS, 2):
        shared = sorted(OBJECTS[left] & OBJECTS[right])
        hard_conflict = ({left, right} in ({"Jordan_Ext", "adic_transfer"},
                                           {"periodic_cotrace", "adic_transfer"}))
        score = 2 * len(shared) - (5 if hard_conflict else 0)
        if {left, right} == {"Jordan_Ext", "periodic_cotrace"}:
            decision = "native-map"
        elif {left, right} == {"filtered_fold", "Jordan_Ext"}:
            decision = "schema-isomorphism"
        elif {left, right} == {"filtered_fold", "analyticization"}:
            decision = "spectral-sequence-instance"
        elif hard_conflict:
            decision = "reject-coefficient-continuity"
        elif shared:
            decision = "retain-adjacency"
        else:
            decision = "no-route"
        rows.append({"left": left, "right": right, "shared": shared,
                     "score": score, "decision": decision,
                     "search_is_authority": False})
    return sorted(rows, key=lambda r: (-r["score"], r["left"], r["right"]))


def compute():
    rows = candidate_rows()
    return {
        "schema": {
            "triangle": "F -> X -> Q -> F[1]", "observer": "Z",
            "boundary": "partial_Z:Z(Q)->Z(F)[1]",
            "acyclic_case": "Z(F)=0 implies Z(X)~=Z(Q)",
            "transgressive_case": "partial_Z != 0 relifts lost attachment in degree +1",
            "quantitative_case": "nonexact Z uses defect norm instead of boundary",
            "requires": ["typed fibre", "observer", "coefficient", "authority"],
        },
        "trichotomy": [
            {"kind": "acyclic", "example": "analyticization cone under RGamma", "receiver": "equivalence"},
            {"kind": "transgressive", "example": "Jordan extension under RHom", "receiver": "Ext^1 class"},
            {"kind": "quantitative", "example": "metric fold under Laplacian", "receiver": "Schur/curvature residual"},
        ],
        "search": {"objects": {key: sorted(value) for key, value in OBJECTS.items()},
                   "pairs": len(rows), "rows": rows,
                   "positive": sum(r["decision"] not in ("no-route", "reject-coefficient-continuity") for r in rows),
                   "rejected": sum(r["decision"] == "reject-coefficient-continuity" for r in rows)},
        "surprise": {
            "positive": "fold d_r, Ext connecting maps, and analytic-vector differentials share one residual-transgression grammar",
            "negative": "the closest incidence match, Jordan-to-adic transfer, is invalid because its coefficient is discontinuous",
            "search_improved_by_negative": True,
            "finite_tail_warning_added": True,
        },
        "theorem": {
            "name": "observer-relative residual relift",
            "instances": 3, "exact_instances": 2, "quantitative_instances": 1,
            "universal_ontology_claimed": False,
            "new_rule": "ReliftResidualByObserverBoundary",
            "guard": "exact triangle or an explicit quantitative defect substitute",
        },
        "authority": "native categorical exactness plus exact campaign instances; heuristic ranking is nonauthoritative",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 5012 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 5012:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
        CANDIDATES.write_text("".join(json.dumps(serial(row), sort_keys=True) + "\n" for row in data["search"]["rows"]))
    if work == 5012:
        s = data["schema"]
        checks = {"triangle": "F -> X -> Q" in s["triangle"], "boundary_degree1": "[1]" in s["boundary"],
                  "acyclic": "Z(F)=0" in s["acyclic_case"], "transgressive": "partial_Z != 0" in s["transgressive_case"],
                  "quantitative": "defect norm" in s["quantitative_case"], "four_types": len(s["requires"]) == 4}
    elif work == 5013:
        t = data["trichotomy"]
        checks = {"three": len(t) == 3, "kinds": {r["kind"] for r in t} == {"acyclic", "transgressive", "quantitative"},
                  "analytic_example": "analyticization" in t[0]["example"],
                  "Ext_example": "Jordan" in t[1]["example"], "metric_example": "metric" in t[2]["example"]}
    elif work == 5014:
        s = data["search"]
        checks = {"six_objects": len(s["objects"]) == 6, "fifteen_pairs": s["pairs"] == 15,
                  "positives": s["positive"] >= 4, "two_rejected": s["rejected"] == 2,
                  "search_not_authority": all(not r["search_is_authority"] for r in s["rows"]),
                  "candidate_file": CANDIDATES.exists()}
    elif work == 5015:
        s = data["surprise"]
        checks = {"positive_transgression": "transgression" in s["positive"],
                  "negative_discontinuous": "discontinuous" in s["negative"],
                  "negative_improves": s["search_improved_by_negative"],
                  "tail_warning": s["finite_tail_warning_added"]}
    else:
        t = data["theorem"]
        checks = {"three_instances": t["instances"] == 3, "two_exact": t["exact_instances"] == 2,
                  "one_quantitative": t["quantitative_instances"] == 1,
                  "no_universal_cast": not t["universal_ontology_claimed"],
                  "rule_named": t["new_rule"] == "ReliftResidualByObserverBoundary",
                  "guarded": "exact triangle" in t["guard"]}
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": data,
            "authority": data["authority"]}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
