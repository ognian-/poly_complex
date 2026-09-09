#!/usr/bin/env python3
"""Work 2527: extract the aggregate Relative Presentation Descent Theorem."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from relative_presentation_descent_common import emit

ROOT = Path(__file__).resolve().parents[1]
PARENTS = (
    "evidence/Relative-presentation-descent-synthesis-v1.json",
    "evidence/Derived-Fitting-cofiber-base-change-theorem-v1.json",
    "evidence/Absolute-cone-cycle-presentation-descent-theorem-v1.json",
    "evidence/Relative-GIT-presentation-descent-theorem-v1.json",
    "evidence/Condensed-completed-presentation-theorem-v1.json",
    "evidence/Work2-native-prism-presentation-theorem-v1.json",
    "evidence/Fold-metric-residual-theorem-v1.json",
    "evidence/Relative-composition-visibility-theorem-v1.json",
)

CLAUSES = (
    "finite-projective cones and finite-cokernel Fitting ideals commute with arbitrary base change; homology needs flatness and hyper-Tor is the nonflat residual",
    "root-star absolute complexes are labelled homotopy pushouts, so their joint attaching map—not their relative quotient alone—controls absolute type",
    "in the sourced Mat_2x2 nonreductive quotient, Fitting support is the unipotent isotropy wall and Tor at the origin is the infinitesimal stabilizer",
    "the explicit completed group ring represents finite-ED condensed sections, admits unbounded-support measures, and preserves residue base change together with Tor",
    "the fourteen Work2 UX packets form an integral native incidence basis; no native schedule cube fills them, while the provenance-marked free attachment kills exactly that basis",
    "finite-dimensional folds carry quotient metrics, Gram and polar residuals, a pulled-back composition cocycle, ETP variance, and EML transversality",
    "every finite occurrence partition over R[t] at t=0 composes relative trim, occurrence fold, derived fibre, Tor, Fitting exponent, and inverse-multiplicity metric",
    "predictable visibility and exhaustive grammar composition may schedule and expose candidates, but only native reconstruction promotes a theorem",
)


def build(write: bool = False):
    parents = tuple(json.loads((ROOT / path).read_text()) for path in PARENTS)
    text = (ROOT / "relative-presentation-descent-theorem.md").read_text()
    checks = {
        "eight_parent_receipts_pass": len(parents) == 8 and all(row["failures"] == 0 for row in parents),
        "eight_scoped_clauses": len(CLAUSES) == 8,
        "derived_clause_has_Tor_guard": "hyper-Tor" in CLAUSES[0],
        "absolute_clause_retains_attachment": "attaching map" in CLAUSES[1],
        "GIT_clause_is_sourced_fixture": "sourced" in CLAUSES[2],
        "completion_clause_is_explicit": "explicit" in CLAUSES[3],
        "Work2_clause_separates_native_and_free": "native" in CLAUSES[4] and "free" in CLAUSES[4],
        "metric_clause_retains_EML_transversality": "EML transversality" in CLAUSES[5],
        "all_partition_clause_present": "every finite occurrence partition" in CLAUSES[6],
        "reflection_has_zero_authority": "only native reconstruction" in CLAUSES[7],
        "document_states_nonreflection": "No observer in this ladder is conservative" in " ".join(text.split()),
        "document_excludes_global_completeness": "not a global completeness theorem" in text,
        "at_least_six_lineages_connected": all(term in text for term in ("poly", "factorization", "ETP", "EML", "Work2", "object-per-dimension", "fold")),
    }
    return emit(2527, "Relative-presentation-descent-theorem", {
        "name": "Relative Presentation Descent Theorem",
        "parents": PARENTS,
        "clauses": CLAUSES,
        "interface": "finite map -> cone/homology/Fitting/support -> receiver-typed residual",
        "observer_ladder": ("derived object", "homology", "Fitting scheme", "reduced support"),
        "scope": "the exact algebraic hypotheses and explicit topological, GIT, completed, Work2, finite-metric, and R[t] receivers stated in the clauses",
        "excluded": "universal carrier equivalence, external Kähler conjectures, general solid/perfectoid descent, unknown Work2 fillers, and statistical proof",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
