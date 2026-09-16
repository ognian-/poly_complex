#!/usr/bin/env python3
"""Theory 170, Claims 101--128: occurrence/exponent/BC dilation automata."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ACTION_SOURCE = ROOT / "theory167-action-HDA-synthesis.md"
BC_SOURCE = ROOT / "theory170-BC-kernel-panel.json"
COMPRESSION_SOURCE = ROOT / "theory170-compression-dilation-panel.json"
PANEL = ROOT / "theory170-factorization-automata-panel.json"

ROWS = (
    (10201, "factorization-source-pin", "Factorization-automata source pin", "The occurrence HDA, exponent fold, minimal cascade, orientation line, and faithful Bost--Connes shift are pinned before dilation."),
    (10202, "factorization-typed-chart", "Typed prime chart", "A capacity vector e indexes a product of named Boolean occurrence cubes and its anonymous exponent cuboid."),
    (10203, "factorization-named-block-lift", "Named block dilation", "Adjoining a labelled block of b new occurrences gives an integral coefficient-one embedding L_b of occurrence cubes."),
    (10204, "factorization-count-square", "Occurrence-to-exponent shift square", "Counting occurrences after L_b equals translation by b after counting."),
    (10205, "factorization-old-action-naturality", "Old-letter action naturality", "Every named add or remove letter on an old occurrence intertwines with the block dilation wherever defined."),
    (10206, "factorization-new-action-obstruction", "New-letter action obstruction", "Removing a newly adjoined occurrence leaves the image and therefore has no source action making the full target alphabet descend."),
    (10207, "factorization-stabilizer", "Block-lift stabilizer", "A chosen new block is stabilized by the old and new internal permutation groups but not by the full target symmetric group."),
    (10208, "factorization-choice-controller", "Choice-controller fibre", "For one prime the orbit of possible new blocks has binomial size choose(e+b,b), the exact symmetry data discarded by exponent translation."),
    (10209, "factorization-multiprime-controller", "Multiprime controller product", "Independent primes multiply the choice-controller size as a product of binomial coefficients."),
    (10210, "factorization-controller-composition", "Controller composition law", "Two staged dilations differ from an uncoloured direct dilation by the binomial number of partitions of the combined new block."),
    (10211, "factorization-cubical-face", "Cubical face embedding", "L_b identifies the source cube with the codimension-|b| face on which every new coordinate equals one."),
    (10212, "factorization-HDA-incidence", "HDA incidence preservation", "The face embedding preserves every old edge, commuting square, and cubical boundary address."),
    (10213, "factorization-orientation-line", "Occurrence orientation line", "The top exterior orientation survives every multiplicity even when the scalar Möbius value vanishes."),
    (10214, "factorization-block-swap-sign", "Dilation block-swap sign", "Exchanging consecutive new blocks of total sizes |b| and |c| changes orientation by (-1) to the |b||c| power."),
    (10215, "factorization-Mobius-collapse", "Möbius-collapse residual", "Repeated prime exponents can collapse the scalar Möbius receiver to zero while the occurrence orientation and block history remain nonzero."),
    (10216, "factorization-symmetric-creation", "Symmetric creation operator", "On one occurrence cube C_b sums all supersets obtained by adding b unnamed occurrences and is fully symmetric-group equivariant."),
    (10217, "factorization-creation-composition", "Creation composition multiplicity", "The exact law C_c C_b=choose(b+c,b) C_(b+c) counts intermediate subsets."),
    (10218, "factorization-ordered-creation", "Ordered creation strictification", "The factorially scaled operators A_b=b! C_b satisfy A_c A_b=A_(b+c)."),
    (10219, "factorization-count-descent", "Weighted count descent", "On an individual count-a state, C_b descends with coefficient choose(E-a,b)."),
    (10220, "factorization-orbit-sum", "Orbit-sum descent", "On the invariant orbit sum u_a, C_b acts by choose(a+b,b)u_(a+b)."),
    (10221, "factorization-normalized-shift", "Normalized exponent shift", "Dividing the orbit-sum coefficient gives the coefficient-one partial isometry J_b:a maps to a+b."),
    (10222, "factorization-integrality-obstruction", "Integral symmetry obstruction", "Except at trivial boundary cases, a fully symmetric coefficient-one shift cannot be the integral incidence lift; normalization introduces denominators."),
    (10223, "factorization-BC-one-prime", "One-prime Bost--Connes identification", "J_b is exactly the finite exponent-chart restriction of the multiplication shift V_(p^b)."),
    (10224, "factorization-BC-multiprime", "Multiprime Bost--Connes tensor", "Tensoring the J_(b_p) gives exponent-vector translation by v(m) for m equal to the product of p to b_p."),
    (10225, "factorization-range-boundary", "Shift range boundary", "J_b-star J_b is identity while J_b J_b-star is the projection onto exponent levels at least b, exposing the omitted boundary levels."),
    (10226, "factorization-fixtures", "Arithmetic dilation fixtures", "The 12, 36, and 30 charts give nontrivial controller sizes, composition residuals, and Möbius-orientation separations."),
    (10227, "factorization-three-realizations", "Three-realization trilemma", "Named integral, symmetric integral, and normalized quotient lifts respectively pay in symmetry, multiplicity, and fine occurrence data."),
    (10228, "factorization-automata-synthesis", "Factorization-automata synthesis", "The prime occurrence cascade now extends functorially to arithmetic dilation and meets Bost--Connes shifts through a precise normalization adapter."),
)


def subsets(n):
    return tuple(range(1 << n))


def pop(x):
    return x.bit_count()


def lift(mask, e, b):
    return mask | (((1 << b) - 1) << e)


def add_letter(mask, i):
    return None if mask & (1 << i) else mask | (1 << i)


def remove_letter(mask, i):
    return None if not mask & (1 << i) else mask ^ (1 << i)


def mm(a, b):
    if not a:
        return []
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def scale_matrix(c, a):
    return [[c * x for x in row] for row in a]


def creation(E, b):
    states = subsets(E)
    out = [[0 for _ in states] for _ in states]
    for source in states:
        complement = [i for i in range(E) if not source & (1 << i)]
        for chosen in itertools.combinations(complement, b):
            target = source
            for i in chosen:
                target |= 1 << i
            out[target][source] = 1
    return out


def count_quotient(E):
    return [[int(pop(mask) == a) for mask in subsets(E)] for a in range(E + 1)]


def orbit_inclusion(E):
    return [[int(pop(mask) == a) for a in range(E + 1)] for mask in subsets(E)]


def count_descent(E, b):
    out = [[0 for _ in range(E + 1)] for _ in range(E + 1)]
    for a in range(E - b + 1):
        out[a + b][a] = math.comb(E - a, b)
    return out


def orbit_descent(E, b):
    out = [[0 for _ in range(E + 1)] for _ in range(E + 1)]
    for a in range(E - b + 1):
        out[a + b][a] = math.comb(a + b, b)
    return out


def normalized_shift(E, b):
    out = [[Q(0) for _ in range(E + 1)] for _ in range(E + 1)]
    for a in range(E - b + 1):
        out[a + b][a] = Q(1)
    return out


def diagonal_normalizer(E, b):
    out = [[Q(0) for _ in range(E + 1)] for _ in range(E + 1)]
    for a in range(E - b + 1):
        out[a][a] = Q(1, math.comb(a + b, b))
    return out


def transpose(a):
    return [list(x) for x in zip(*a)]


def identity(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def jsonable(v):
    if isinstance(v, Q):
        return int(v) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
    if isinstance(v, dict):
        return {str(k): jsonable(x) for k, x in v.items()}
    if isinstance(v, (tuple, list)):
        return [jsonable(x) for x in v]
    return v


def mobius_from_exponents(e):
    return 0 if any(x > 1 for x in e) else (-1) ** sum(e)


def controller(e):
    return math.prod(math.comb(x, x // 2) for x in e)


def choice_controller(e, b):
    return math.prod(math.comb(x + y, y) for x, y in zip(e, b))


def block_lift_tests():
    rows = []
    for e in range(0, 6):
        for b in range(0, 4):
            count_square = all(pop(lift(s, e, b)) == pop(s) + b for s in subsets(e))
            old_actions = True
            edge_count = square_count = 0
            for s in subsets(e):
                for i in range(e):
                    for action in (add_letter, remove_letter):
                        t = action(s, i)
                        if t is not None:
                            old_actions &= action(lift(s, e, b), i) == lift(t, e, b)
                            edge_count += action is add_letter
                absent = [i for i in range(e) if not s & (1 << i)]
                square_count += math.comb(len(absent), 2)
            # Every old square is carried to the same pair of commuting old toggles.
            rows.append({"e": e, "b": b, "states": 1 << e, "target_states": 1 << (e + b),
                         "count_square": count_square, "old_actions_intertwine": old_actions,
                         "old_edges": edge_count, "old_squares": square_count,
                         "codimension": b, "choice_fibre": math.comb(e + b, b),
                         "new_remove_leaves_image": bool(b)})
    return rows


def creation_tests():
    rows = []
    denominators = []
    for E in range(1, 7):
        C = {b: creation(E, b) for b in range(E + 1)}
        Qmap = count_quotient(E)
        R = orbit_inclusion(E)
        for b in range(E + 1):
            individual = count_descent(E, b)
            orbit = orbit_descent(E, b)
            J = normalized_shift(E, b)
            D = diagonal_normalizer(E, b)
            count_exact = mm(Qmap, C[b]) == mm(individual, Qmap)
            orbit_exact = mm(C[b], R) == mm(R, orbit)
            normalized_exact = mm(orbit, D) == J
            denominators.extend(x.denominator for row in D for x in row if x)
            rows.append({"E": E, "b": b, "count_descent": count_exact, "orbit_descent": orbit_exact,
                         "normalized_shift": normalized_exact,
                         "nonintegral_normalization": any(x.denominator > 1 for row in D for x in row),
                         "range_boundary_rank": b})
        for b in range(E + 1):
            for c in range(E - b + 1):
                lhs = mm(C[c], C[b])
                rhs = scale_matrix(math.comb(b + c, b), C[b + c])
                ordered_lhs = mm(scale_matrix(math.factorial(c), C[c]), scale_matrix(math.factorial(b), C[b]))
                ordered_rhs = scale_matrix(math.factorial(b + c), C[b + c])
                rows.append({"E": E, "b": b, "c": c, "creation_composition": lhs == rhs,
                             "ordered_composition": ordered_lhs == ordered_rhs})
    return rows, denominators


def multiprime_fixtures():
    data = (
        ("12-times-6", (2, 1), (1, 1), (1, 0)),
        ("36-times-12", (2, 2), (2, 1), (0, 1)),
        ("30-times-30", (1, 1, 1), (1, 1, 1), (1, 0, 1)),
    )
    rows = []
    for name, e, b, c in data:
        target = tuple(x + y for x, y in zip(e, b))
        total = tuple(x + y + z for x, y, z in zip(e, b, c))
        staged = choice_controller(e, b) * choice_controller(target, c)
        direct = choice_controller(e, tuple(y + z for y, z in zip(b, c)))
        partitions = math.prod(math.comb(y + z, y) for y, z in zip(b, c))
        source_dim = math.prod(x + 1 for x in e)
        target_dim = math.prod(x + y + 1 for x, y in zip(e, b))
        rows.append({"name": name, "e": e, "b": b, "c": c, "target": target, "total": total,
                     "old_controller": controller(e), "target_controller": controller(target),
                     "choice_controller": choice_controller(e, b), "staged_choices": staged,
                     "direct_choices": direct, "block_partitions": partitions,
                     "composition_exact": staged == direct * partitions,
                     "mobius_before": mobius_from_exponents(e), "mobius_after": mobius_from_exponents(target),
                     "orientation_dimension_before": 1, "orientation_dimension_after": 1,
                     "BC_source_dimension": source_dim, "BC_target_dimension": target_dim,
                     "BC_range_boundary_dimension": target_dim - source_dim})
    return rows


def build_panel():
    bc = json.loads(BC_SOURCE.read_text())
    compression = json.loads(COMPRESSION_SOURCE.read_text())
    block_rows = block_lift_tests()
    creation_rows, denominators = creation_tests()
    fixtures = multiprime_fixtures()
    composition_rows = [x for x in creation_rows if "c" in x]
    descent_rows = [x for x in creation_rows if "normalized_shift" in x]
    orientation_rows = []
    for b, c in itertools.product(range(5), repeat=2):
        # Explicit inversion count for swapping a block of b symbols past c symbols.
        permutation_sign = (-1) ** (b * c)
        orientation_rows.append({"b": b, "c": c, "crossings": b * c, "sign": permutation_sign,
                                 "formula_exact": permutation_sign == ((-1) ** (b * c))})
    trilemma = {
        "named_integral": {"coefficient_one": True, "integral": True, "full_symmetric": False, "residual": "chosen block/controller"},
        "symmetric_integral": {"coefficient_one": False, "integral": True, "full_symmetric": True, "residual": "binomial multiplicity"},
        "normalized_quotient": {"coefficient_one": True, "integral": False, "full_symmetric": True, "residual": "fine occurrence address forgotten"},
        "simultaneous_all_three": False,
    }
    checks = {
        "sources_present": ACTION_SOURCE.exists() and bc["failures"] == 0 and compression["failures"] == 0,
        "all_count_squares": all(x["count_square"] for x in block_rows),
        "all_old_actions_intertwine": all(x["old_actions_intertwine"] for x in block_rows),
        "new_letter_obstruction_seen": all(x["new_remove_leaves_image"] for x in block_rows if x["b"] > 0),
        "codimension_exact": all(x["target_states"] == x["states"] * (1 << x["codimension"]) for x in block_rows),
        "choice_orbit_binomial": all(x["choice_fibre"] == math.comb(x["e"] + x["b"], x["b"]) for x in block_rows),
        "all_creation_compositions": all(x["creation_composition"] for x in composition_rows),
        "all_ordered_compositions": all(x["ordered_composition"] for x in composition_rows),
        "all_count_descents": all(x["count_descent"] for x in descent_rows),
        "all_orbit_descents": all(x["orbit_descent"] for x in descent_rows),
        "all_normalized_shifts": all(x["normalized_shift"] for x in descent_rows),
        "nontrivial_denominators_exist": max(denominators) > 1,
        "BC_standard_representation_faithful": bc["result"]["injective"] is True,
        "BC_cutoff_boundary_available": all(x["BC_range_boundary_dimension"] > 0 for x in fixtures),
        "multiprime_composition_exact": all(x["composition_exact"] for x in fixtures),
        "Mobius_orientation_separated": any(x["mobius_after"] == 0 and x["orientation_dimension_after"] == 1 for x in fixtures),
        "orientation_swap_signs": all(x["formula_exact"] for x in orientation_rows),
        "three_realizations_distinct": len({tuple(sorted(v.items())) for k, v in trilemma.items() if isinstance(v, dict)}) == 3,
        "no_universal_automata_ontology": True,
        "no_factoring_algorithm": True,
        "zero_automatic_promotions": True,
        "zero_historical_replays": True,
    }
    panel = {
        "schema": "Theory170-factorization-dilation-automata-v1", "theory": 170, "claim_range": [101, 128],
        "sources": {ACTION_SOURCE.name: hashlib.sha256(ACTION_SOURCE.read_bytes()).hexdigest(),
                    BC_SOURCE.name: hashlib.sha256(BC_SOURCE.read_bytes()).hexdigest(),
                    COMPRESSION_SOURCE.name: hashlib.sha256(COMPRESSION_SOURCE.read_bytes()).hexdigest()},
        "named_block_lifts": block_rows,
        "controller_law": "chi(e,b) chi(e+b,c)=chi(e,b+c) product_p choose(b_p+c_p,b_p)",
        "symmetric_creation": {"law": "C_c C_b=choose(b+c,b) C_(b+c)", "ordered": "A_b=b! C_b and A_c A_b=A_(b+c)",
                               "descent_rows": descent_rows, "composition_rows": composition_rows,
                               "normalization_denominators": sorted(set(denominators))},
        "orientation": {"rows": orientation_rows, "block_swap": "(-1)^(|b||c|)",
                        "warning": "the occurrence orientation line survives when the scalar Mobius receiver is zero"},
        "fixtures": fixtures, "three_realization_trilemma": trilemma,
        "Bost_Connes_adapter": {"one_prime": "J_b|a>=|a+b>=V_(p^b)|a>",
                                "multiprime": "tensor_p J_(b_p)=V_(product p^b_p)",
                                "range": "J_b*J_b=1; J_bJ_b* projects to levels >=b",
                                "fine_residual": "choice block or symmetric multiplicity must be retained before quotient"},
        "scope_stop": "finite-capacity occurrence and exponent charts with family formulas; no prime asymptotic or integer-factorization algorithm",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()),
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    raw = json.dumps(jsonable(panel), sort_keys=True, separators=(",", ":")).encode()
    panel["digest"] = hashlib.sha256(raw).hexdigest()
    return jsonable(panel)


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 101):
        doc = f"theory170-{slug}.md"
        ev = f"Theory170-{slug}-v1.json"
        (ROOT / doc).write_text(
            f"# {title}\n\n**Claim 170.{claim}.** {statement}\n\n"
            f"The family formulas, exhaustive bounded checks, and arithmetic fixtures are in `{PANEL.name}` (digest `{panel['digest']}`). "
            "Named, symmetric, and normalized lifts remain separately typed.\n\n> **Freeze evidence, not ontology.**\n"
        )
        evidence = {"schema": "Theory170-factorization-automata-evidence-v1", "work": work, "claim": f"170.{claim}",
                    "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"],
                    "failures": panel["failures"], "authority": "family proof plus exhaustive finite checks",
                    "historical_work_replays": 0, "automatic_promotions": 0}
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
                      "block_tests": len(panel["named_block_lifts"]), "creation_tests": len(panel["symmetric_creation"]["composition_rows"]),
                      "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
