#!/usr/bin/env python3
"""Theory 144 response-prism charter, Works 5602--5606."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory144_common import ROOT, emit, materialize, phase_common


ENTRIES = {
  5602: ("theory144-campaign-charter.md", "Theory 144 campaign charter", """
Theory 144 consists of Works 5602--5751. Its construction centre is a
Fermat--node response prism joining the order-21 IVHS section, a relative or
global higher-Chow cycle, filtered nearby periods, and Tate/condensed
realizations. Parallel tracks compute superconnection Krein channels,
deform the explicit projective-Anosov representation, and attack the four
open semantic residual cells. No historical Work is replayed.
"""),
  5603: ("theory144-prism-authority-contract.md", "Response-prism authority contract", """
A prism face is typed by source family, base, cycle complex, coefficient
category, filtration, branch, normalization, and locality. A commuting local
or formal face cannot be promoted to a global algebraic comparison without
its cap, admissibility, specialization, convergence, algebraization, and
descent obligations. Missing faces and nonzero curvatures remain first-class
results.
"""),
  5604: ("theory144-benchmark-braid-charter.md", "Theory 144 benchmark braid", """
The Kähler track tests a genuine bounded-complex/superconnection lift rather
than degree-zero positivity. The Hodge track tests an explicit Fermat--node
cycle and regulator rather than the universal conjecture. The condensed
track tests a chosen-untilt family rather than an implicit field map. The Lie
track tests a controlled deformation neighbourhood rather than lattice
classification. Each may return a construction or a sharp obstruction.
"""),
  5605: ("theory144-search-promotion-contract.md", "Search and promotion contract", """
Response spectra are compared across weight, connection, and normalization
perturbations. Grammar search may combine two through four typed result
objects and may retain partial similarities. Neither ranking nor route count
is proof: a candidate enters the executable grammar only after a fresh native
argument with identical interfaces, guards, and residuals.
"""),
  5606: ("theory144-prospective-controls.md", "Theory 144 prospective controls", """
Sixty answer-blind packet commitments and sixty-four hostile casts are frozen
before mathematical outcomes. They distinguish local precycles from global
higher-Chow classes, residue coefficients from nonzero regulators, formal
jets from algebraic families, chosen untilts from varying-untilt descent,
degree-zero blocks from superconnections, Anosov openness from lattice
stability, and cellular fillers from semantically flat relation cells.
"""),
}
SLUGS = {w: "Theory144-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory144-governance-panel.json"
COMMITMENTS = ROOT / "theory144-prospective-commitments.jsonl"
HOSTILES = ROOT / "theory144-hostile-controls.json"

PACKETS = (
 "governance", "prism-interface", "degeneration-source", "chow-precycle",
 "chow-cap", "regulator", "IVHS-prism", "nearby-prism", "Tate-prism",
 "prism-assembly", "Kahler-complex", "Kahler-Krein", "Kahler-lift",
 "Kahler-verdict", "Lie-deformation", "Lie-spectrum", "Lie-boundary",
 "cycle-composite", "cycle-root", "cycle-norm", "cycle-valuation",
 "spectral-search", "grammar-search", "native-promotions", "benchmark-braid",
 "assurance", "formal", "atlas-grammar", "integration", "synthesis",
)
HOSTILE_KINDS = (
 "local-precycle-is-global-Chow", "local-residue-is-nonzero-regulator",
 "formal-jet-is-algebraic-family", "fixed-Fermat-is-classic-Hodge",
 "chosen-untilt-is-varying-descent", "Tate-object-is-field-map",
 "degree-zero-is-superconnection", "Krein-count-is-positive-factorization",
 "Anosov-open-is-lattice-open", "one-family-is-Lie-classification",
 "cellular-filler-is-semantic-flatness", "cycle-similarity-is-comparison-map",
 "quotient-response-is-full-response", "spectral-stability-is-proof",
 "grammar-route-is-theorem", "untyped-residual-is-functorial",
)


def baseline():
    atlas = json.loads((ROOT/"atlas-deltas/theory143/atlas/manifest.json").read_text())
    grammar = json.loads((ROOT/"atlas-deltas/theory143/grammar-manifest.json").read_text())
    return {
      "atlas_counts": atlas["top_level_overlay"]["global_counts"],
      "atlas_digest": atlas["target_semantic_digest"],
      "grammar_count": grammar["target_length"],
      "grammar_digest": grammar["target_digest"],
      "historical_replays": 0,
    }


def commitments():
    rows = []
    for packet in PACKETS:
        for polarity in ("construction-or-sharp-separator", "scope-stop-retained"):
            seed = f"T144:{packet}:{polarity}:sealed-before-result"
            rows.append({
              "id": f"T144-H-{packet}-{len(rows):02d}", "packet": packet,
              "commitment": hashlib.sha256(seed.encode()).hexdigest(),
              "answer_withheld": True,
            })
    return rows


def hostiles():
    return [{"id":f"T144-X-{kind}-{i}","kind":kind,"expected":"reject"}
            for kind in HOSTILE_KINDS for i in range(4)]


def compute():
    return {
      "planned_range":[5602,5751], "planned_works":150,
      "packets":list(PACKETS), "baseline":baseline(),
      "primary":"typed Fermat--node response prism with native construction and retained curvature",
      "prism_faces":["IVHS moving section","higher-Chow specialization",
                     "filtered nearby period","Tate/condensed realization"],
      "parallel":["superconnection Krein channels","discrete-Lie deformation spectrum",
                  "four semantic residual cells","perturbation-stable reflective search"],
      "commitments":len(commitments()), "hostiles":len(hostiles()),
      "historical_replays":0,
    }


def checks(work, panel):
    if work == 5602:
        return {"range150":panel["planned_range"]==[5602,5751],
                "packets30":len(PACKETS)==30,
                "parent_nodes5398":panel["baseline"]["atlas_counts"]["nodes"]==5398,
                "parent_routes138036":panel["baseline"]["atlas_counts"]["proof_routes"]==138036,
                "parent_grammar4706":panel["baseline"]["grammar_count"]==4706,
                "no_replay":panel["historical_replays"]==0}
    if work == 5603:
        text=(ROOT/ENTRIES[work][0]).read_text()
        return {"faces4":len(panel["prism_faces"])==4,
                "types":all(x in text for x in ("filtration","normalization","locality")),
                "global_guards":all(x in text for x in ("cap","admissibility","specialization","convergence","algebraization","descent"))}
    if work == 5604:
        return {"parallel4":len(panel["parallel"])==4,
                "Kahler":"superconnection" in (ROOT/ENTRIES[work][0]).read_text(),
                "Hodge":"universal conjecture" in (ROOT/ENTRIES[work][0]).read_text(),
                "Lie":"lattice classification" in (ROOT/ENTRIES[work][0]).read_text()}
    if work == 5605:
        text=(ROOT/ENTRIES[work][0]).read_text()
        return {"three_perturbations":all(x in text for x in ("weight","connection","normalization")),
                "arity_range":"two through four" in text,
                "native_gate":"fresh native" in text}
    return {"commitments60":len(commitments())==60,
            "commitments_unique":len({x["commitment"] for x in commitments()})==60,
            "withheld":all(x["answer_withheld"] for x in commitments()),
            "hostiles64":len(hostiles())==64,
            "classes16":len({x["kind"] for x in hostiles()})==16,
            "all_reject":all(x["expected"]=="reject" for x in hostiles())}


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    panel = compute()
    if write and work == 5602:
        PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    if write and work == 5606:
        COMMITMENTS.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in commitments()))
        HOSTILES.write_text(json.dumps(hostiles(),sort_keys=True,indent=2)+"\n")
    body = {"document":ENTRIES[work][0],"panel":PANEL.name,"result":panel,
            "authority":"prospective typed campaign design; no mathematical outcome encoded"}
    result = emit(work,SLUGS[work],body,
                  {**phase_common(work,ENTRIES[work][0]),**checks(work,panel)},write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    run(args.work,args.write)

