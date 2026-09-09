#!/usr/bin/env python3
"""Work 2345: freeze candidate-blind questions before all successor search."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2345-relative-strategy-prospective-questions/v1"
ARCHIVE = "evidence/Relative-strategy-prospective-questions-v1.json"

LANES = {
    "relative-strategy": (
        ("RS01", "Which C4 source value survives a definition-level census?", "8 vertices, 12 edges, connected, b1=5", "census yields b1=3 or is convention-dependent"),
        ("RS02", "Does fixed-boundary SM embed in absolute SM?", "every relative facet is an absolute face", "a relative generator is absent absolutely"),
        ("RS03", "Is it contravariantly monotone in the frozen boundary?", "B subset B' gives SM(K rel B') subset SM(K rel B)", "explicit reversed containment"),
        ("RS04", "Is strategy topology subdivision invariant?", "absolute and relative Betti profiles agree", "P2 and sd(P2) disagree while object homotopy agrees"),
    ),
    "effectivity": (
        ("EF01", "Are all BQ8 Cech cocycles gauge-effective?", "one gauge orbit with Q8 stabilizer", "more than one orbit"),
        ("EF02", "Does strict descent differ from weak presentations?", "1 strict representative and 64 weak triples", "counts coincide"),
        ("EF03", "Can isotropy survive effectivization?", "stabilizer has order 8", "effective quotient is discrete"),
        ("EF04", "Can a prestack pass coherence but fail effectivity?", "nonempty descent groupoid over empty global fibre", "every local datum globalizes"),
    ),
    "spectral-coupling": (
        ("SC01", "Can a relative strategy loop carry nontrivial sign monodromy?", "twisted cellular differential is multiplication by 2", "all rank-one local systems trivial"),
        ("SC02", "Does an object differential form a signed bicomplex with it?", "both mixed squares vanish", "a mixed square is nonzero"),
        ("SC03", "Is there a nonzero typed d2 transgression?", "d2 is multiplication by 2", "zigzag has no target or is zero"),
        ("SC04", "Does coefficient change alter the transgression?", "integral torsion, rational cancellation, mod-2 survival differ", "all coefficient views coincide"),
    ),
    "completion": (
        ("CP01", "Is every reduction Z/2^(n+1) to Z/2^n surjective?", "two lifts for every residue", "a residue has no lift"),
        ("CP02", "Does the countable tower meet the ML R1lim gate?", "surjective plus countable hypotheses verified", "an unstated completion inference is needed"),
        ("CP03", "Does termwise ML commute with the bounded total model used here?", "source theorem hypotheses match every term", "one term fails ML"),
        ("CP04", "Can finite stages alone prove an arbitrary completed comparison?", "no; gate remains closed", "campaign silently promotes completion"),
    ),
    "ramified": (
        ("RA01", "Does the Eisenstein pi^2=2 tower have 2^n residues mod pi^n?", "exact enumeration through n=8", "cardinality mismatch"),
        ("RA02", "Are its bonding maps surjective?", "every lower class lifts", "a lower class has no lift"),
        ("RA03", "Does componentwise residue addition recover ramified carry?", "hostile 1+1 separates it", "no carry defect"),
        ("RA04", "Does a multiplicative residue inverse limit determine tilting addition?", "explicit collision blocks inference", "addition is reconstructed without extra law"),
    ),
    "connection": (
        ("CN01", "Is the metric residual a covariant Cech 1-cochain?", "gauge conjugation law holds exactly", "residual depends noncovariantly on frames"),
        ("CN02", "Does its covariant coboundary vanish for composable transitions?", "flat triple gives zero", "flat control has curvature"),
        ("CN03", "Does noncomposable transition data create curvature?", "curved triple has nonzero matrix residual", "all local isometries force zero"),
        ("CN04", "Does nonlinear Hessian transport require a gradient correction?", "chain-rule correction is nonzero off critical locus", "Hessian is always tensorial"),
    ),
    "receivers": (
        ("RV01", "Does relative folding preserve boundary and carry residual separately?", "value, boundary, and residual receipts all close", "one coordinate is erased"),
        ("RV02", "Can Witt-Hensel precision receive the strategy transgression?", "rank-two coefficient adapter closes", "coefficient types mismatch"),
        ("RV03", "Can partial-apartment holonomy receive connection curvature?", "loop product and Cech curvature map through a typed adapter", "only scalar coincidence exists"),
        ("RV04", "Can EML/factorization/object-rank receive without carrier identification?", "lossy adapters record kernels", "an isomorphism is asserted"),
    ),
    "reflection": (
        ("RF01", "Does full strategy allocation cover lower-maximal facets?", "at least one allocated route uses each maximal-size stratum", "allocation purifies first"),
        ("RF02", "Does pure allocation miss a natively true lower route?", "held-out certified route absent from pure batch", "pure finds every certified route"),
        ("RF03", "Does topology retain advantage over uniform and score-only at equal budget?", "typed yield table records the difference", "no yield difference"),
        ("RF04", "Are all searched paths retained after score erasure?", "route and disposition counts agree exactly", "any rejected or low-score path disappears"),
    ),
}


def build(write=False):
    questions = tuple({"id": qid, "lane": lane, "question": question,
                       "success": success, "falsifier": falsifier}
                      for lane, rows in LANES.items() for qid, question, success, falsifier in rows)
    checks = {
        "eight_lanes": len(LANES) == 8,
        "four_questions_per_lane": all(len(rows) == 4 for rows in LANES.values()),
        "thirty_two_questions": len(questions) == 32,
        "identifiers_unique": len({q["id"] for q in questions}) == 32,
        "all_have_success_and_falsifier": all(q["success"] and q["falsifier"] for q in questions),
        "C4_conflict_asked_not_assumed": questions[0]["id"] == "RS01" and "census" in questions[0]["question"],
        "search_authority_absent": all("score" not in q for q in questions),
        "completion_guard_present": any(q["id"] == "CP04" for q in questions),
        "lower_maximal_test_frozen": any(q["id"] == "RF02" for q in questions),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "questions": questions,
        "freeze_precedes_search": True,
        "search_not_run": True,
        "authority": "prospective candidate-blind question freeze",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
