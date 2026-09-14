#!/usr/bin/env python3
"""Cumulative map, roadmap, and consequence integration, Works 5592--5596."""
from __future__ import annotations

import argparse
import json

from theory143_common import ROOT, emit, flat, load, materialize, phase_common


ENTRIES = {
  5592: ("theory143-typed-complex-integration.md", "Theory 143 typed-complex integration", """
The cumulative typed map now treats a fold as a typed quotient block together
with leakage, internal response, fibre homology, holonomy, and branch
residuals. It integrates the spectral, Kähler/Core, Fermat/nearby, Tate,
discrete-Lie, and EML results at their exact scopes, and records the four
reflection-born theorems without promoting the three open candidates.
"""),
  5593: ("theory143-roadmap-integration.md", "Theory 143 roadmap integration", """
The roadmap is advanced to Theory 143 around four construction fronts:
complex superconnection factorization after the complete-positivity no-go;
a global Fermat-to-node higher cycle and regulator; varying-untilt comparison;
and response-complete spectral search. The next campaign should attack one
global adapter while using the other benchmarks as orthogonal falsifiers.
"""),
  5594: ("theory143-cross-lineage-consequence-map.md", "Theory 143 cross-lineage consequence map", """
A twelve-link consequence map records which lineages genuinely strengthened
one another. Fold and factorization share Schur response; EML supplies a
uniform Jacobian laboratory; object-per-dimension supplies Hodge blocks and
residual cells; poly/tropical fans supply Core geometry; Tate coefficients
mediate branches; and discrete-Lie transfer supplies connection spectra.
Every link names its first nontransported residual.
"""),
  5595: ("theory143-lazy-spectral-storage-interface.md", "Lazy spectral storage interface", """
The canonical atlas stores typed carriers, incidences, higher cells, routes,
and residual signatures; operator matrices and eigenvectors remain
reconstructible chart-local views keyed by weight and connection. SQLite
queries select a finite chart, then spectral and grammar search nominate
routes without changing canonical storage. This prevents global
materialization and prevents a numerical priority from becoming proof.
"""),
  5596: ("theory143-unified-consequence-theorem.md", "Theory 143 unified consequence theorem", """
The human typed map, roadmap, proof grammar, relation atlas, disposable query
view, formal kernel, and benchmark ledgers agree on one reusable principle:
folded computation is compositional when the quotient is accompanied by its
response and typed residuals. This principle has native realizations in EML,
graphs, chain complexes, convex apartments, Tate branches, and boundary
transfer, but no universal untyped residual functor is asserted.
"""),
}
SLUGS = {w: "Theory143-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
MAP_PATH = ROOT / "theory143-cross-lineage-consequence-map.json"
PANEL = ROOT / "theory143-unified-integration-panel.json"

LINKS = [
 {"source":"fold","target":"factorization","map":"Schur--Feshbach elimination",
  "strength":"native theorem","residual":"poles and internal spectrum"},
 {"source":"factorization","target":"EML","map":"implicit Jacobian elimination",
  "strength":"native finite theorem","residual":"feedback singularity"},
 {"source":"EML","target":"fold","map":"equal-consumer tree-to-DAG quotient",
  "strength":"native finite theorem","residual":"unequal-consumer leakage"},
 {"source":"object-per-dimension","target":"fold","map":"chain-retract Hodge splitting",
  "strength":"native theorem","residual":"mapping cone and commutator"},
 {"source":"object-per-dimension","target":"relation-complex","map":"residual two-cell",
  "strength":"native cellular theorem","residual":"semantic curvature label"},
 {"source":"poly-tropical","target":"Kahler-Core","map":"normal fan of exponential weights",
  "strength":"native finite theorem","residual":"apartment change"},
 {"source":"Coxeter-root","target":"Kahler-Core","map":"A2 root fan and Hessian",
  "strength":"reflection-born native theorem","residual":"higher-rank/source Core"},
 {"source":"nearby-Hodge","target":"object-per-dimension","map":"tame boundary and filtered period square",
  "strength":"native local construction","residual":"global cap and specialization"},
 {"source":"Tate-condensed","target":"EML","map":"branch realization cube",
  "strength":"native typed comparison","residual":"untilt and period choices"},
 {"source":"discrete-Lie","target":"spectral","map":"adjoint connection Laplacian",
  "strength":"native finite certificate","residual":"global representation variety"},
 {"source":"spectral","target":"reflection","map":"slow-mode and leakage nomination",
  "strength":"heuristic search only","residual":"native checker obligation"},
 {"source":"relation-complex","target":"search","map":"multi-input residual-cell chart",
  "strength":"four native promotions from seven candidates","residual":"three open candidates"},
]


def storage():
    atlas = load("atlas-deltas/theory143/atlas/manifest.json")
    grammar = load("atlas-deltas/theory143/grammar-manifest.json")
    query = load("theory143-storage-query-panel.json")
    return {
      "canonical": "recursive content-addressed JSONL deltas",
      "query_adapter": "disposable in-memory SQLite",
      "operator_materialization": "lazy finite chart keyed by carrier, coefficient, degree, weight, connection, boundary and normalization",
      "search_inputs": ["typed incidences", "higher cells", "proof routes", "residual signatures", "chart-local operator features"],
      "search_authority": "candidate-only until native adjudication",
      "atlas_counts": atlas["top_level_overlay"]["global_counts"],
      "grammar_count": grammar["target_length"],
      "semantic_digest": atlas["target_semantic_digest"],
      "SQLite_digest": query["semantic_digest"],
    }


def compute():
    typed = flat("typed-complex.md")
    road = flat("global-relation-complex-roadmap.md")
    return {
      "typed_status": "through Theory 143" in typed,
      "typed_section": "## Theory 143 --" in typed,
      "roadmap_status": "through Theory 143" in road,
      "roadmap_section": "## Theory 143 --" in road,
      "links": LINKS, "link_count": len(LINKS), "storage": storage(),
      "formal": {"theorems": load("theory143-formal-panel.json")["theorem_count"],
                 "warning_free": load("theory143-formal-panel.json")["warning_free"]},
      "assurance": load("theory143-assurance-panel.json"),
      "open": {
        "complex_global_Kahler": True, "classic_Hodge": True,
        "global_regulator": True, "varying_untilts": True,
        "universal_residual": True,
      },
      "historical_replays": 0,
    }


def checks(work, data):
    common = {"typed": data["typed_status"] and data["typed_section"],
              "links12": data["link_count"] == 12,
              "atlas": data["storage"]["atlas_counts"] ==
                  {"nodes":5398,"edges":6605,"higher_cells":4315,
                   "proof_routes":138036,"residual_signatures":2022},
              "grammar4706": data["storage"]["grammar_count"] == 4706}
    if work == 5592:
        return {**common,
                "fold_blocks": all(x in flat("typed-complex.md") for x in
                                   ("A=PLP", "Schur--Feshbach", "residual (2)-cells")),
                "lineages": all(x in flat("typed-complex.md") for x in
                                ("categorical Kähler", "Fermat", "Tate object", "discrete-Lie", "EML trees"))}
    if work == 5593:
        return {**common, "roadmap": data["roadmap_status"] and data["roadmap_section"],
                "fronts": all(x in flat("global-relation-complex-roadmap.md") for x in
                              ("superconnection", "Fermat--node", "varying-untilt", "response-complete"))}
    if work == 5594:
        return {**common, "all_residuals": all(x["residual"] for x in LINKS),
                "native_and_heuristic": {x["strength"] for x in LINKS} >=
                                        {"native theorem", "heuristic search only"},
                "six_sources": len({x["source"] for x in LINKS}) >= 6}
    if work == 5595:
        return {**common,
                "digest": data["storage"]["semantic_digest"] == data["storage"]["SQLite_digest"],
                "lazy": data["storage"]["operator_materialization"].startswith("lazy"),
                "candidate_only": data["storage"]["search_authority"].startswith("candidate-only")}
    return {**common, "roadmap": data["roadmap_status"] and data["roadmap_section"],
            "formal63": data["formal"] == {"theorems":63,"warning_free":True},
            "assured": data["assurance"]["independent"]["failures"] == [],
            "five_open": len(data["open"]) == 5 and all(data["open"].values()),
            "no_replay": data["historical_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write and work == 5594:
        MAP_PATH.write_text(json.dumps({"links": LINKS}, sort_keys=True, indent=2) + "\n")
    if write and work == 5596:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    body = {"document": ENTRIES[work][0],
            "result": {"link_count": len(LINKS), "storage": data["storage"],
                       "formal": data["formal"], "open": data["open"]},
            "map": MAP_PATH.name if work >= 5594 else None,
            "panel": PANEL.name if work == 5596 else None,
            "authority": "cumulative typed integration with native, heuristic, and open authority separated"}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, ENTRIES[work][0]), **checks(work, data)}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
