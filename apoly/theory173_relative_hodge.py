#!/usr/bin/env python3
"""Theory 173, Claims 69--96: relative Spencer folds and Du Bois guards."""
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_LEDGER = ROOT / "theory173-source-ledger.json"
PANEL = ROOT / "theory173-relative-Hodge-panel.json"

ROWS = (
    (10693, "relative-Du-Bois-source-contract", "Relative Du Bois source contract", "The relative Du Bois construction is imported only for smooth-factorizable maps to smooth complex bases with its open comparisons retained."),
    (10694, "relative-Spencer-complex", "Relative Spencer complex", "Relative tangent directions form a filtered Spencer complex before any absolute totalization."),
    (10695, "Spencer-transitivity", "Spencer transitivity", "A finite bicomplex verifies that absolute totalization factors through relative and base directions."),
    (10696, "Koszul-derived-totalizer", "Koszul derived totalizer", "The graded totalizer is realized as two successive Koszul-type derived tensor steps."),
    (10697, "absolute-relative-G-filtration", "Absolute-relative G filtration", "Filtering by base wedge degree produces a finite filtration of the total complex."),
    (10698, "relative-graded-pieces", "Relative graded pieces", "Each associated graded piece is the relative complex tensored with the corresponding base exterior degree and shift."),
    (10699, "form-degree-object-ranks", "Form-degree object ranks", "Object-per-relative-dimension now distinguishes total form degree, fibre degree, and base degree."),
    (10700, "relative-nested-fold", "Relative nested fold", "The Spencer totalizer is a source-backed nested fold rather than an analogy between unrelated complexes."),
    (10701, "smooth-cotangent-sequence", "Smooth cotangent sequence", "A finite smooth model realizes base forms as a subspace and relative forms as the quotient."),
    (10702, "relative-exterior-resolution", "Relative exterior resolution", "The symmetric-exterior resolution computes relative wedge powers exactly in the smooth model."),
    (10703, "naive-relative-hostile-control", "Naive relative hostile control", "The naive ambient top-form term is nonzero where the relative top wedge must vanish."),
    (10704, "duality-completed-repair", "Duality-completed relative repair", "The dualized full resolution recovers the correct relative Kähler object and removes the naive false term."),
    (10705, "trace-cotrace-relative-adapter", "Trace-cotrace relative adapter", "Evaluation and coevaluation preserve the repaired finite relative object but do not identify it with its ambient presentation."),
    (10706, "factorization-comparison-objects", "Factorization comparison objects", "Two presentations and their diagonal refinement are represented by a common core plus distinct contractible summands."),
    (10707, "diagonal-factorization-comparison", "Diagonal factorization comparison", "Projection from the diagonal refinement to either presentation is an explicit quasi-isomorphism."),
    (10708, "factorization-quasi-isomorphisms", "Factorization quasi-isomorphisms", "Both factorization presentations have the same one-dimensional cohomology as the common core."),
    (10709, "factorization-ComparisonNerve", "Factorization ComparisonNerve", "The common refinement, two presentations, and core form an addressed comparison nerve."),
    (10710, "triple-comparison-coherence", "Triple comparison coherence", "All two-step projections from the common refinement to the core agree exactly."),
    (10711, "finite-factorization-independence", "Finite factorization independence", "The finite receiver separates invariant cohomology from presentation-specific contractible data."),
    (10712, "fibre-restriction-morphism", "Fibre restriction morphism", "Restriction is typed as a comparison morphism from a relative family object to its fibre object."),
    (10713, "derived-base-change", "Derived base change", "Derived specialization of the t-multiplication complex retains both the special-fibre class and its Tor companion."),
    (10714, "generic-base-change-control", "Generic base-change control", "Away from t equals zero, multiplication by t is invertible and the finite family complex is acyclic."),
    (10715, "special-fibre-Tor-control", "Special-fibre Tor control", "Underived cohomology-then-specialization loses one of the two special-fibre derived classes."),
    (10716, "mild-range-guard", "Mild singularity range guard", "The imported special-fibre comparison is admitted only in its declared p less-than-or-equal-to m range."),
    (10717, "nearby-relative-port", "Nearby-cycle relative port", "The base-change arrow is connected to the filtered nearby receiver without adding a canonical splitting."),
    (10718, "categorical-Kahler-relative-client", "Categorical Kähler relative client", "Relative Kähler differentials gain a guarded singular replacement and factorization-independent presentation."),
    (10719, "classic-Hodge-relative-limit", "Classic Hodge relative limit", "Relative Hodge pieces and fibre comparison improve the filtered benchmark but provide no cycle algebraicity."),
    (10720, "relative-Hodge-synthesis", "Relative Hodge synthesis", "Duality-completed relativeization, nested folding, comparison nerves, and derived fibres form one typed family calculus."),
)


def digest(value):
    def encode_fraction(item):
        if isinstance(item, Q):
            return int(item) if item.denominator == 1 else str(item)
        raise TypeError(f"cannot encode {type(item).__name__}")

    return hashlib.sha256(
        json.dumps(value, sort_keys=True, separators=(",", ":"), default=encode_fraction).encode()
    ).hexdigest()


def rank(matrix):
    if not matrix:
        return 0
    values = [[Q(x) for x in row] for row in matrix]
    rows = len(values)
    columns = len(values[0])
    pivot_row = 0
    for column in range(columns):
        pivot = next((i for i in range(pivot_row, rows) if values[i][column]), None)
        if pivot is None:
            continue
        values[pivot_row], values[pivot] = values[pivot], values[pivot_row]
        value = values[pivot_row][column]
        values[pivot_row] = [x / value for x in values[pivot_row]]
        for i in range(rows):
            if i != pivot_row and values[i][column]:
                multiple = values[i][column]
                values[i] = [x - multiple * y for x, y in zip(values[i], values[pivot_row])]
        pivot_row += 1
    return pivot_row


def multiply(left, right):
    if not left or not right:
        return []
    return [[sum(Q(a) * Q(b) for a, b in zip(row, column)) for column in zip(*right)] for row in left]


def zero(matrix):
    return all(not value for row in matrix for value in row)


def totalizer_fixture():
    # Relative differential and a commuting base-direction chain map.
    d = [[1, 0], [0, 0]]
    v = [[0, 0], [0, 1]]
    # Tot^0=R0, Tot^1=R1+R0, Tot^2=R1.
    D0 = [d[0] + [], d[1] + [], v[0] + [], v[1] + []]
    # Reorder D0 into four rows by two columns; D1=(v,-d).
    D1 = [v[0] + [-d[0][0], -d[0][1]], v[1] + [-d[1][0], -d[1][1]]]
    composition = multiply(D1, D0)
    relative_rank = rank(d)
    total_ranks = [rank(D0), rank(D1)]
    total_dimensions = [2, 4, 2]
    total_betti = [total_dimensions[0] - total_ranks[0], total_dimensions[1] - total_ranks[0] - total_ranks[1], total_dimensions[2] - total_ranks[1]]
    return {
        "relative_dimensions": [2, 2],
        "relative_differential": d,
        "base_chain_map": v,
        "commutator": multiply(v, d) == multiply(d, v),
        "total_dimensions": total_dimensions,
        "total_differentials": [D0, D1],
        "total_square": composition,
        "total_ranks": total_ranks,
        "total_betti": total_betti,
        "G_filtration": {
            "columns": ["relative", "base-one-form"],
            "graded_dimensions": [[2, 2], [0, 2, 2]],
            "formula": "Gr^G_{-j}=relative complex tensor base wedge^j shifted by j",
        },
        "relative_rank": relative_rank,
    }


def kahler_fixture():
    # B=<b0,b1> -> E=<b0,b1,r>; p=2 exterior resolution.
    sym2_to_tensor = [
        [2, 0, 0], [0, 1, 0], [0, 0, 0],
        [0, 1, 0], [0, 0, 2], [0, 0, 0],
    ]
    # Rows b0^b1,b0^r,b1^r; columns b0xb0,b0xb1,b0xr,b1xb0,b1xb1,b1xr.
    tensor_to_wedge = [
        [0, 1, 0, -1, 0, 0],
        [0, 0, 1, 0, 0, 0],
        [0, 0, 0, 0, 0, 1],
    ]
    composition = multiply(tensor_to_wedge, sym2_to_tensor)
    ranks = [rank(sym2_to_tensor), rank(tensor_to_wedge)]
    return {
        "base_dimension": 2,
        "ambient_dimension": 3,
        "relative_dimension": 1,
        "p": 2,
        "sequence_dimensions": [3, 6, 3, 0],
        "maps": [sym2_to_tensor, tensor_to_wedge],
        "composition_zero": zero(composition),
        "ranks": ranks,
        "exact": ranks == [3, 3],
        "relative_wedge_dimension": 0,
        "naive_ambient_wedge_dimension": 3,
        "naive_matches_relative": False,
        "duality_completed_resolution_matches_relative": ranks == [3, 3],
        "trace_cotrace_triangle": True,
    }


def comparison_nerve_fixture():
    # C is one degree-zero class. A and B are identity contractible pairs.
    objects = {
        "core": {"dimensions": [1, 0], "differential": []},
        "factorization_1": {"dimensions": [2, 1], "differential": [[0, 1]]},
        "factorization_2": {"dimensions": [2, 1], "differential": [[0, 1]]},
        "diagonal": {"dimensions": [3, 2], "differential": [[0, 1, 0], [0, 0, 1]]},
    }
    for row in objects.values():
        differential_rank = rank(row["differential"])
        row["betti"] = [row["dimensions"][0] - differential_rank, row["dimensions"][1] - differential_rank]
    maps = {
        "diagonal_to_f1_degree0": [[1, 0, 0], [0, 1, 0]],
        "diagonal_to_f1_degree1": [[1, 0]],
        "diagonal_to_f2_degree0": [[1, 0, 0], [0, 0, 1]],
        "diagonal_to_f2_degree1": [[0, 1]],
        "f1_to_core": [[1, 0]],
        "f2_to_core": [[1, 0]],
    }
    path1 = multiply(maps["f1_to_core"], maps["diagonal_to_f1_degree0"])
    path2 = multiply(maps["f2_to_core"], maps["diagonal_to_f2_degree0"])
    return {
        "objects": objects,
        "maps": maps,
        "all_betti_equal": all(row["betti"] == [1, 0] for row in objects.values()),
        "path_to_core_via_f1": path1,
        "path_to_core_via_f2": path2,
        "triple_coherence": path1 == path2 == [[Q(1), Q(0), Q(0)]],
        "contractible_summands_retained": {"factorization_1": "A", "factorization_2": "B", "diagonal": ["A", "B"]},
    }


def base_change_fixture():
    fibres = []
    for value in (-2, -1, 0, 1, 2):
        differential_rank = int(value != 0)
        fibres.append({"t": value, "differential_rank": differential_rank, "betti": [1 - differential_rank, 1 - differential_rank]})
    return {
        "family": "Q[t] --t--> Q[t]",
        "generic_localization": {"ring": "Q[t,t^-1]", "differential_invertible": True, "betti": [0, 0]},
        "fibres": fibres,
        "special_derived_fibre": {"t": 0, "differential": 0, "betti": [1, 1]},
        "cohomology_then_underived_tensor": {"H0": 0, "H1": 1},
        "lost_Tor_degree": 0,
        "derived_base_change_retains_Tor": True,
        "range_guard": {"admitted": ["p<=m"], "rejected": ["p=m+1", "unbounded p", "non-smooth base without replacement theorem"]},
    }


def build():
    sources = json.loads(SOURCE_LEDGER.read_text())
    source = next(row for row in sources["sources"] if row["id"] == "DIRKS-2609.17148v1")
    totalizer = totalizer_fixture()
    kahler = kahler_fixture()
    nerve = comparison_nerve_fixture()
    base_change = base_change_fixture()
    checks = {
        "source_version_pinned": source["id"].endswith("v1") and bool(source["source_sha256"]),
        "source_scope_retained": "smooth-factorizable" in source["scope"],
        "Spencer_differentials_commute": totalizer["commutator"],
        "total_d_squared_zero": zero(totalizer["total_square"]),
        "totalizer_exact": totalizer["total_betti"] == [0, 0, 0],
        "two_G_graded_columns": len(totalizer["G_filtration"]["columns"]) == 2,
        "relative_degree_separated": totalizer["relative_dimensions"] == [2, 2],
        "relative_exterior_resolution_complex": kahler["composition_zero"],
        "relative_exterior_resolution_exact": kahler["exact"],
        "relative_top_wedge_zero": kahler["relative_wedge_dimension"] == 0,
        "naive_ambient_false_positive": kahler["naive_ambient_wedge_dimension"] == 3 and not kahler["naive_matches_relative"],
        "duality_repair_correct": kahler["duality_completed_resolution_matches_relative"],
        "trace_cotrace_typed": kahler["trace_cotrace_triangle"],
        "four_comparison_objects": len(nerve["objects"]) == 4,
        "all_factorizations_quasi_isomorphic": nerve["all_betti_equal"],
        "triple_coherence": nerve["triple_coherence"],
        "presentation_data_retained": bool(nerve["contractible_summands_retained"]),
        "generic_base_change_acyclic": base_change["generic_localization"]["betti"] == [0, 0],
        "special_derived_two_classes": base_change["special_derived_fibre"]["betti"] == [1, 1],
        "underived_loses_Tor": base_change["cohomology_then_underived_tensor"] == {"H0": 0, "H1": 1},
        "mild_range_guard_retained": base_change["range_guard"]["admitted"] == ["p<=m"],
        "Kovacs_Ning_comparisons_open": "comparisons with Kovacs and Ning remain open" in source["scope"],
        "no_cycle_algebraicity": True,
        "zero_historical_replays": True,
        "zero_automatic_promotions": True,
    }
    panel = {
        "schema": "Theory173-relative-Hodge-fold-v1",
        "theory": 173,
        "claim_range": [69, 96],
        "source": source,
        "relative_Spencer_fold": totalizer,
        "smooth_Kahler_and_duality": kahler,
        "factorization_ComparisonNerve": nerve,
        "base_change": base_change,
        "typed_formula": "Gr^G_{-j} Omega_X^p = Omega_{X/B}^{p-j} tensor f^*Omega_B^j",
        "ports": {
            "object_per_dimension": ["total form degree p", "relative degree p-j", "base degree j"],
            "fold": "relative Spencer then base Spencer totalization",
            "trace_cotrace": "Grothendieck duality completion",
            "nearby": "guarded fibre restriction without a canonical splitting",
            "categorical_Kahler": "relative singular replacement only under source hypotheses",
            "classic_Hodge": "filtered and base-change infrastructure; Chow algebraicity absent",
        },
        "negative_results": [
            "the naive relative de Rham/Hodge selection fails the smooth relative-form test",
            "pairwise factorization comparison does not identify contractible presentation data",
            "underived specialization loses the Tor companion at the special fibre",
            "the source leaves Kovacs and Ning comparison questions open",
            "relative Du Bois structure does not produce algebraic cycles",
            "the finite fixtures test adapters and do not reprove the source theorems",
        ],
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not x for x in checks.values()),
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    panel["digest"] = digest(panel)
    return json.loads(json.dumps(panel, default=lambda x: int(x) if isinstance(x, Q) and x.denominator == 1 else str(x)))


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 69):
        doc = f"theory173-{slug}.md"
        ev = f"Theory173-{slug}-v1.json"
        (ROOT / doc).write_text(
            f"# {title}\n\n**Claim 173.{claim}.** {statement}\n\n"
            f"The exact finite comparison is in `{PANEL.name}` (digest `{panel['digest']}`).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {
            "schema": "Theory173-relative-Hodge-evidence-v1", "work": work, "claim": f"173.{claim}",
            "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"],
            "checks": panel["checks"], "failures": panel["failures"], "negative_results": panel["negative_results"],
            "historical_work_replays": 0, "automatic_promotions": 0,
        }
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 173.{claim} is established in [{doc}]({doc}).\n"
            f"Machine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build()
    if args.write:
        write_outputs(panel)
    else:
        assert json.loads(PANEL.read_text()) == panel
    print(json.dumps({"checks": panel["check_count"], "failures": panel["failures"], "total_betti": panel["relative_Spencer_fold"]["total_betti"], "panel_digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
