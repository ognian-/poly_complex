#!/usr/bin/env python3
"""Work 2252: freeze answer-blind valuation--coset discovery queries."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2252-valuation-coset-prospective-queries/v1"
ARCHIVE = "evidence/Valuation-coset-prospective-queries-v1.json"
DOCUMENT = "valuation-coset-prospective-queries.md"
THEOREM = "evidence/Finite-valuation-coset-residual-coherence-v1.json"
THEOREM_SHA = "94ab4d65ae0ef65da07176bd30348c22e7c82c8282ca36569c432ec1711dea8c"

SPECS = (
 ("triple apartment transition cocycle", ("address", "stabilizer", "groupoid")),
 ("canonical global residual", ("address", "stabilizer", "fold")),
 ("projection fibre homotopy", ("fold", "nerve", "topology")),
 ("global fold Lipschitz", ("fold", "metric", "address")),
 ("Euclidean residual correction", ("clip", "excess", "metric")),
 ("arbitrary relation-disk curvature", ("curvature", "Stokes", "relation")),
 ("square-link transfer", ("CAT0", "link", "fold")),
 ("degree-curvature hyperbolicity", ("degree", "curvature", "dynamics")),
 ("local relation completeness", ("relation", "ETP", "factorization")),
 ("degree confluence modulo proof", ("degree", "ETP", "confluence")),
 ("valuation characterization of stability", ("valuation", "degree", "dynamics")),
 ("higher tame-wild components", ("tame-wild", "component", "dimension")),
 ("prime reduction walls", ("factorization", "Newton", "valuation")),
 ("hyperfield cancellation completeness", ("hyperfield", "cancellation", "coefficient")),
 ("toric apartment compactification", ("toric", "apartment", "boundary")),
 ("slope-flag building axioms", ("HN", "building", "flag")),
 ("type-independent Coxeter plugin", ("Coxeter", "action", "type")),
 ("global apartment ComparisonNerve", ("ComparisonNerve", "apartment", "topology")),
 ("native Work2 quadratic completion", ("Work2", "completion", "rank")),
 ("derived BGP span", ("BGP", "span", "component")),
 ("generalized EML wall jet", ("EML", "jet", "wall")),
 ("EML-apartment monodromy", ("EML", "monodromy", "address")),
 ("relative-rank differential integration", ("Stokes", "object-rank", "differential")),
 ("constraint-cell systems", ("constraint", "equations", "fibre")),
 ("nonnormal quotient repair", ("groupoid", "span", "residual")),
 ("stacky stabilizer residual", ("stack", "stabilizer", "address")),
 ("nontrivial coefficient valuations", ("p-adic", "coefficient", "valuation")),
 ("condensed perfectoid atlas", ("condensed", "perfectoid", "apartment")),
 ("geometric rule mutation", ("meta-grammar", "rule", "geometry")),
 ("homological candidate sieve", ("homology", "search", "soundness")),
 ("lossless proof compression", ("proof", "higher-cell", "compression")),
 ("minimal all-lineage carrier test", ("global", "carrier", "obstruction")),
)


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    text = (ROOT / DOCUMENT).read_text()
    queries = tuple({
        "id": f"VCQ{i:02d}", "question": question, "tags": tags,
        "success_test": text.split(f"| VCQ{i:02d} |", 1)[1].split("|", 2)[1].strip(),
        "forbidden_shortcut": "no conclusion may be used as a premise; heuristic score has no authority",
    } for i, (question, tags) in enumerate(SPECS, 1))
    checks = {
        "theorem_content_pin_exact": sha(THEOREM) == THEOREM_SHA,
        "thirty_two_queries": len(queries) == 32,
        "ids_consecutive_and_unique": tuple(q["id"] for q in queries) == tuple(f"VCQ{i:02d}" for i in range(1, 33)),
        "all_queries_have_three_tags": all(len(q["tags"]) == 3 for q in queries),
        "all_queries_have_success_tests": all(q["success_test"] for q in queries),
        "all_forbid_score_authority": all("score has no authority" in q["forbidden_shortcut"] for q in queries),
        "document_has_thirty_two_rows": sum(line.startswith("| VCQ") for line in text.splitlines()) == 32,
        "search_not_yet_executed": "inputs to heuristic search, not conclusions" in text,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "contract": "prospective answer-blind question freeze",
        "queries": queries,
        "input_theorem": {"path": THEOREM, "sha256": THEOREM_SHA},
        "search_authority": "candidate visibility only",
        "promotion_gate": "score-free native reconstruction",
        "retention": "all ranked and unranked alternatives",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
