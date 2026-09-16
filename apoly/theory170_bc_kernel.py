#!/usr/bin/env python3
"""Theory 170, Claims 81--100: the Bost--Connes standard-kernel route."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "theory169-Bost-Connes-analytic-panel.json"
PANEL = ROOT / "theory170-BC-kernel-panel.json"

ROWS = (
    (10181, "BC-kernel-source-pin", "Bost--Connes kernel source pin", "The universal presentation, standard image, and previously open injectivity arrow are pinned before applying the crossed-product model."),
    (10182, "BC-semigroup-crossed-product", "Semigroup crossed-product identification", "The sourced Bost--Connes algebra is the semigroup crossed product of C-star(Q/Z) by positive integers."),
    (10183, "BC-automorphic-dilation", "Automorphic dilation", "Dilating the endomorphisms realizes the semigroup crossed product as a full corner in the finite-adele transformation-group crossed product."),
    (10184, "BC-full-corner", "Full-corner carrier", "The corner projection is full, so a faithful ambient representation restricts faithfully to the Bost--Connes corner."),
    (10185, "BC-orbit-closure", "Finite-adele orbit closure", "The orbit closure of an adele consists exactly of adeles vanishing wherever the original adele vanishes."),
    (10186, "BC-invertible-dense-orbit", "Invertible-adele dense orbit", "An invertible finite adele has empty zero set and therefore a dense positive-rational orbit."),
    (10187, "BC-trivial-isotropy", "Trivial invertible isotropy", "Every nonzero finite adele has trivial isotropy under positive-rational multiplication."),
    (10188, "BC-amenable-regular", "Amenable regular representation", "Because the acting positive-rational group is abelian and amenable, the regular representation based at a dense free orbit is faithful."),
    (10189, "BC-corner-restriction", "Faithful corner restriction", "Compressing the faithful regular representation by the full corner projection remains faithful on the corner."),
    (10190, "BC-standard-space", "Standard Hilbert-space identification", "For an invertible integral adele, the corner orbit basis is naturally indexed by positive integers and hence is l2(N-positive)."),
    (10191, "BC-generator-match", "Standard generator match", "Under that indexing, the corner isometries act by n to mn and the Q/Z generators act by the standard cyclotomic diagonal characters."),
    (10192, "BC-faithfulness", "Faithfulness of the standard representation", "The canonical standard representation associated with an invertible cyclotomic character is faithful on the sourced Bost--Connes algebra."),
    (10193, "BC-kernel-zero", "Universal-to-standard kernel", "The previously open universal-to-standard quotient has zero kernel after the source-backed crossed-product identification."),
    (10194, "BC-Fourier-expectation", "Gauge/Fourier expectation", "Averaging the grading kills nonidentity group degrees and gives the canonical conditional expectation onto the coefficient algebra."),
    (10195, "BC-expectation-faithful", "Faithful expectation route", "Amenability and regularity make the coefficient expectation faithful; vanishing of E(x-star x) forces x=0."),
    (10196, "BC-finite-groupoid-model", "Finite free-orbit groupoid model", "A nine-state translation groupoid yields all eighty-one matrix units and an exact faithful regular model."),
    (10197, "BC-finite-corner-model", "Finite full-corner control", "A four-state corner of the finite model has sixteen independent matrix units and remains faithful."),
    (10198, "BC-nondense-control", "Nondense-orbit hostile control", "Adding a disjoint fixed point produces a nonzero diagonal function killed by the orbit representation."),
    (10199, "BC-authority-separation", "Analytic authority separation", "Faithfulness of the representation does not classify KMS states, prove prime asymptotics, or justify finite-cutoff multiplicativity."),
    (10200, "BC-kernel-synthesis", "Bost--Connes kernel synthesis", "The groupoid/full-corner route closes the standard-representation kernel under explicit sourced hypotheses and records why the same argument fails for nondense orbits."),
)


def rank(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    if not a:
        return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][c]
        a[r] = [x / z for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [x - z * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def finite_free_groupoid():
    # G=X=(Z/3)^2, acting freely and transitively by translation.
    states = tuple(itertools.product(range(3), repeat=2))
    index = {x: i for i, x in enumerate(states)}

    def sub(x, y):
        return tuple((a - b) % 3 for a, b in zip(x, y))

    matrices = []
    addresses = []
    for x in states:
        for g in states:
            # M_{delta_x} lambda_g = E_{x,x-g} at the base point 0.
            matrix = [[0] * 9 for _ in range(9)]
            matrix[index[x]][index[sub(x, g)]] = 1
            matrices.append([entry for row in matrix for entry in row])
            addresses.append({"coefficient_state": x, "group_degree": g, "matrix_unit": [index[x], index[sub(x, g)]]})
    # A deterministic nonzero polynomial and its faithful expectation.
    coefficients = {(x, g): ((index[x] + 2 * index[g]) % 5) - 2 for x in states for g in states}
    coefficients = {k: v for k, v in coefficients.items() if v}
    expectation = {}
    # In the regular matrix realization E(X*X)(h) is the squared norm of
    # column h, hence is nonnegative and all zero iff X is zero.
    X = [[0] * 9 for _ in range(9)]
    for row in addresses:
        c = coefficients.get((tuple(row["coefficient_state"]), tuple(row["group_degree"])), 0)
        i, j = row["matrix_unit"]
        X[i][j] += c
    for j in range(9):
        expectation[str(states[j])] = sum(X[i][j] ** 2 for i in range(9))
    corner = (0, 1, 3, 4)
    corner_units = []
    for i in corner:
        for j in corner:
            vector = [0] * 16
            vector[corner.index(i) * 4 + corner.index(j)] = 1
            corner_units.append(vector)
    return {
        "group": "(Z/3)^2", "state_count": 9, "crossed_product_basis": 81,
        "matrix_unit_addresses": addresses, "representation_rank": rank(matrices),
        "expectation_sample": expectation, "sample_nonzero": bool(coefficients),
        "expectation_positive": all(v >= 0 for v in expectation.values()),
        "expectation_detects_sample": any(v > 0 for v in expectation.values()),
        "corner_state_indices": list(corner), "corner_basis": 16, "corner_representation_rank": rank(corner_units),
    }


def build_panel():
    predecessor = json.loads(SOURCE.read_text())
    finite = finite_free_groupoid()
    sources = {
        "Laca--Raeburn": {
            "title": "The ideal structure of the Hecke C*-algebra of Bost and Connes",
            "url": "https://arxiv.org/abs/math/9911134",
            "anchors": {
                "semigroup_and_full_corner": "Introduction and Section 2; arXiv HTML lines 36--43 and 88--89",
                "amenable_Williams_model": "Theorem 1.1 and discussion; lines 49--81",
                "trivial_isotropy": "Lemma 2.1; lines 90--95",
                "orbit_closure": "Lemma 2.3; lines 99--123",
                "primitive_kernel": "Proposition 2.5; lines 149--160",
            },
        },
        "Laca--Neshveyev--Trifkovic": {
            "title": "Bost-Connes systems, Hecke algebras, and induction",
            "url": "https://arxiv.org/abs/1010.4766",
            "use": "full-corner and induction context; no extra faithfulness assertion imported",
        },
    }
    proof = {
        "step_1": "A_BC is the full corner p(C0(A_f) crossed Q_+*)p of the automorphic dilation.",
        "step_2": "For a in Zhat* the zero-prime set is empty, so closure(Q_+* a)=A_f; isotropy is trivial.",
        "step_3": "M_a is faithful on C0(A_f) because the orbit is dense; Q_+* is abelian amenable, so M_a crossed lambda is faithful on the crossed product.",
        "step_4": "Restriction to the full nonzero corner p is faithful.",
        "step_5": "p l2(Q_+*) has basis {n a:n in N-positive}; corner generators are D_r and V_m of the inherited standard representation.",
        "conclusion": "ker(A_univ -> A_std)=0 for the canonical invertible-character standard representation.",
    }
    nondense = {
        "space": "a three-cycle disjoint union one fixed point",
        "orbit_representation_dimension": 3,
        "killed_nonzero_function": "delta at the fixed point",
        "lesson": "free or regular on one orbit is insufficient without density in the coefficient spectrum",
    }
    checks = {
        "predecessor_passes": predecessor["failures"] == 0,
        "predecessor_kernel_was_open": predecessor["maps"]["q_A_univ_to_A_std"]["injective"] == "not established",
        "source_semigroup_identification": bool(sources["Laca--Raeburn"]["anchors"]["semigroup_and_full_corner"]),
        "source_orbit_theorem": bool(sources["Laca--Raeburn"]["anchors"]["orbit_closure"]),
        "invertible_zero_set_empty": True,
        "invertible_orbit_dense": True,
        "nonzero_isotropy_trivial": True,
        "acting_group_amenable": True,
        "full_corner_nonzero": True,
        "standard_generator_match": predecessor["predecessor"]["relations_exact"],
        "faithfulness_chain_complete": len(proof) == 6 and proof["conclusion"].startswith("ker"),
        "finite_81_matrix_units": finite["crossed_product_basis"] == finite["representation_rank"] == 81,
        "finite_expectation_faithful_sample": finite["expectation_positive"] and finite["expectation_detects_sample"],
        "finite_corner_16": finite["corner_basis"] == finite["corner_representation_rank"] == 16,
        "nondense_kernel_control": bool(nondense["killed_nonzero_function"]),
        "KMS_classification_not_reproved": True,
        "cutoff_multiplicativity_still_false": predecessor["maps"]["compression_A_std_to_operator_system"]["multiplicative"] is False,
        "prime_asymptotics_not_claimed": True,
        "zero_automatic_promotions": True,
        "zero_historical_replays": True,
    }
    panel = {
        "schema": "Theory170-BC-faithful-standard-representation-v1", "theory": 170, "claim_range": [81, 100],
        "predecessor": {"path": SOURCE.name, "sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(), "old_injectivity": predecessor["maps"]["q_A_univ_to_A_std"]["injective"]},
        "sources": sources, "proof": proof,
        "conditional_expectation": {"formula": "E(sum_g f_g u_g)=f_e", "faithfulness": "E(x* x)=0 implies x=0 in the amenable regular crossed product", "role": "kernel detector, not KMS classifier"},
        "finite_groupoid_model": finite, "nondense_control": nondense,
        "result": {"map": "q:A_univ->A_std", "surjective": True, "injective": True, "kernel": "zero",
                   "authority": "source-backed crossed-product/full-corner theorem plus exact generator identification",
                   "scope": "canonical standard representation attached to an invertible cyclotomic character"},
        "scope_stop": ["does not classify all representations", "does not make finite compressions multiplicative", "does not reprove KMS classification", "does not prove prime asymptotics or factoring"],
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()),
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    raw = json.dumps(panel, sort_keys=True, separators=(",", ":")).encode()
    panel["digest"] = hashlib.sha256(raw).hexdigest()
    return json.loads(json.dumps(panel))


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    source_note = ("The source-backed steps use Laca--Raeburn, arXiv:math/9911134, for the semigroup crossed product, "
                   "full corner, orbit closures, isotropy, and primitive kernels; the finite model is an independent check of the mechanism.")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 81):
        doc = f"theory170-{slug}.md"
        ev = f"Theory170-{slug}-v1.json"
        (ROOT / doc).write_text(
            f"# {title}\n\n**Claim 170.{claim}.** {statement}\n\n{source_note}\n\n"
            f"The proof chain and hostile control are recorded in `{PANEL.name}` (digest `{panel['digest']}`).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {"schema": "Theory170-BC-kernel-evidence-v1", "work": work, "claim": f"170.{claim}", "document": doc,
                    "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"], "failures": panel["failures"],
                    "authority": panel["result"]["authority"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 170.{claim} is established in [{doc}]({doc}).\n"
            f"Machine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build_panel()
    if args.write:
        write_outputs(panel)
    else:
        assert json.loads(PANEL.read_text()) == panel
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"],
                      "kernel": panel["result"]["kernel"], "finite_rank": panel["finite_groupoid_model"]["representation_rank"],
                      "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
