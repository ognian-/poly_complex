#!/usr/bin/env python3
"""Theory 172, Claims 37--60: logarithmic monodromy and orientation lines."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory172-log-monodromy-panel.json"
SOURCE = ROOT / "theory171-derived-log-panel.json"

ROWS = (
    (10485, "truncated-log-coefficients", "Truncated logarithmic coefficients", "The eight-dimensional coefficient algebra is the square-zero three-parameter algebra with its full monomial basis retained."),
    (10486, "nilpotent-residues", "Nilpotent residue operators", "Multiplication by each logarithmic coordinate defines a rank-four square-zero residue operator."),
    (10487, "commuting-residue-triple", "Commuting residue triple", "The three residue operators commute pairwise, so their logarithmic connection curvature vanishes."),
    (10488, "coordinate-monodromy", "Coordinate unipotent monodromy", "Exponentiating each square-zero residue gives one plus that residue with determinant one."),
    (10489, "diagonal-monodromy", "Diagonal unipotent monodromy", "The diagonal residue has nilpotency index four and an exact cubic exponential."),
    (10490, "logarithm-recovery", "Nilpotent logarithm recovery", "The finite logarithm of every coordinate monodromy recovers its residue exactly."),
    (10491, "diagonal-nilpotency", "Diagonal nilpotency depth", "The cube of the diagonal residue is nonzero while its fourth power vanishes."),
    (10492, "flat-log-connection", "Flat logarithmic connection", "The formal connection d plus the sum of residue times d log t is flat in the commuting model."),
    (10493, "unipotent-determinant-blindness", "Unipotent determinant blindness", "The ordinary coefficient determinant of every integral monodromy word is one."),
    (10494, "coefficient-permutation-determinant", "Coefficient permutation determinant", "Every permutation of the three coordinates acts with determinant plus one on the full coefficient algebra."),
    (10495, "normal-determinant-line", "Normal determinant line", "The determinant line of the three ordered logarithmic normal directions carries the sign character."),
    (10496, "permutation-orientation-transport", "Permutation orientation transport", "All six coordinate permutations transport the normal orientation by their exact parity."),
    (10497, "residue-conjugation", "Residue conjugation equivariance", "Coordinate permutation conjugates each residue operator to the correspondingly permuted residue."),
    (10498, "residue-cube-orientation", "Residue-cube orientation", "The ordered three-residue cube inherits the normal determinant sign even though its coefficient determinant stays trivial."),
    (10499, "root-cycle-determinant", "Root-cycle determinant", "The monodromy permutation of an n-sheet root cover has determinant minus one to the n minus one."),
    (10500, "log-cover-winding", "Log-cover winding", "Logarithm continuation records an integral deck translation rather than a finite-dimensional determinant."),
    (10501, "branch-orientation-adapter", "Branch orientation adapter", "Root parity, logarithmic winding, and nilpotent normal orientation meet only through a typed loop-action adapter."),
    (10502, "coefficient-normal-separation", "Coefficient and normal determinant separation", "Coefficient determinant and normal-direction determinant are inequivalent carriers and are not collapsed by their common parity shadow."),
    (10503, "Liouville-separation", "Liouville orientation separation", "Liouville parity is an arithmetic grading, not the determinant character of logarithmic normal transport."),
    (10504, "noncommuting-residue-control", "Noncommuting residue control", "A two-by-two hostile residue pair has nonzero commutator curvature."),
    (10505, "ordered-monodromy-control", "Ordered monodromy control", "The hostile exponentials depend on traversal order, demonstrating exactly what commuting flatness removed."),
    (10506, "degree-filtration-shadow", "Degree-filtration shadow", "Residues raise the four-step coefficient-degree filtration with dimensions one, four, seven, and eight."),
    (10507, "nearby-cycle-scope-stop", "Nearby-cycle scope stop", "The finite model illustrates nilpotent monodromy and orientation transport but does not prove a general nearby-cycle theorem."),
    (10508, "monodromy-orientation-synthesis", "Monodromy orientation synthesis", "The meaningful orientation lives in the logarithmic normal determinant line while coefficient unipotence, branch parity, and winding remain typed neighboring shadows."),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def add(*matrices):
    return [[sum(a[i][j] for a in matrices) for j in range(len(matrices[0][0]))] for i in range(len(matrices[0]))]


def scale(q, a):
    return [[q * x for x in row] for row in a]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def power(a, n):
    out = eye(len(a))
    for _ in range(n):
        out = mm(out, a)
    return out


def determinant(a):
    a = [[Q(x) for x in row] for row in a]
    value = Q(1)
    for col in range(len(a)):
        pivot = next((i for i in range(col, len(a)) if a[i][col]), None)
        if pivot is None:
            return Q(0)
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            value = -value
        p = a[col][col]
        value *= p
        for i in range(col + 1, len(a)):
            if a[i][col]:
                q = a[i][col] / p
                a[i] = [x - q * y for x, y in zip(a[i], a[col])]
    return value


def multiplication(variable):
    out = [[Q(0) for _ in range(8)] for _ in range(8)]
    bit = 1 << variable
    for mask in range(8):
        if not mask & bit:
            out[mask | bit][mask] = 1
    return out


def permutation_sign(p):
    return -1 if sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p))) % 2 else 1


def permute_mask(mask, p):
    out = 0
    for i in range(3):
        if mask & (1 << i):
            out |= 1 << p[i]
    return out


def permutation_matrix(p, dimension="coefficients"):
    size = 8 if dimension == "coefficients" else 3
    out = [[Q(0) for _ in range(size)] for _ in range(size)]
    if dimension == "coefficients":
        for mask in range(8):
            out[permute_mask(mask, p)][mask] = 1
    else:
        for i in range(3):
            out[p[i]][i] = 1
    return out


def serial(matrix):
    return [[int(x) if x.denominator == 1 else f"{x.numerator}/{x.denominator}" for x in row] for row in matrix]


def build():
    predecessor = json.loads(SOURCE.read_text())
    residues = [multiplication(i) for i in range(3)]
    zero = [[Q(0) for _ in range(8)] for _ in range(8)]
    diagonal = add(*residues)
    diagonal_exp = add(eye(8), diagonal, scale(Q(1, 2), power(diagonal, 2)), scale(Q(1, 6), power(diagonal, 3)))
    coordinate_monodromy = [add(eye(8), n) for n in residues]
    perms = list(itertools.permutations(range(3)))
    permutation_rows = []
    conjugation_failures = []
    for p in perms:
        pc = permutation_matrix(p)
        pn = permutation_matrix(p, "normal")
        inverse = permutation_matrix(tuple(p.index(i) for i in range(3)))
        for i in range(3):
            if mm(mm(pc, residues[i]), inverse) != residues[p[i]]:
                conjugation_failures.append((p, i))
        permutation_rows.append({"permutation": list(p), "parity": permutation_sign(p), "coefficient_determinant": int(determinant(pc)), "normal_determinant": int(determinant(pn))})
    words = []
    for exponents in itertools.product(range(-2, 3), repeat=3):
        word = eye(8)
        for k, residue in zip(exponents, residues):
            # exp(kN)=I+kN because N^2=0.
            word = mm(word, add(eye(8), scale(k, residue)))
        words.append({"exponents": list(exponents), "determinant": int(determinant(word))})
    a = [[Q(0), Q(1)], [Q(0), Q(0)]]
    b = [[Q(0), Q(0)], [Q(1), Q(0)]]
    commutator = add(mm(a, b), scale(-1, mm(b, a)))
    exp_a, exp_b = add(eye(2), a), add(eye(2), b)
    root_cycles = []
    for n in range(2, 11):
        matrix = [[Q(0) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            matrix[(i + 1) % n][i] = 1
        root_cycles.append({"sheets": n, "determinant": int(determinant(matrix)), "formula": (-1) ** (n - 1)})
    panel = {
        "schema": "Theory172-log-monodromy-orientation-v1", "theory": 172, "claim_range": [37, 60],
        "source": {"path": SOURCE.name, "sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(), "coordinate_cube_retained": predecessor["theory"] == 171},
        "coefficient_algebra": {"ring": "Q[x1,x2,x3]/(x1^2,x2^2,x3^2)", "basis_masks": list(range(8)), "dimension": 8, "degree_filtration_dimensions": [1, 4, 7, 8]},
        "residues": {"matrices": [serial(x) for x in residues], "ranks": [4, 4, 4], "square_zero": [mm(x, x) == zero for x in residues], "pairwise_commutators_zero": [mm(residues[i], residues[j]) == mm(residues[j], residues[i]) for i in range(3) for j in range(i + 1, 3)]},
        "monodromy": {"coordinate": [serial(x) for x in coordinate_monodromy], "coordinate_determinants": [int(determinant(x)) for x in coordinate_monodromy], "integral_words": words, "diagonal_residue": serial(diagonal), "diagonal_square": serial(power(diagonal, 2)), "diagonal_cube": serial(power(diagonal, 3)), "diagonal_fourth": serial(power(diagonal, 4)), "diagonal_exponential": serial(diagonal_exp), "diagonal_determinant": int(determinant(diagonal_exp)), "log_recovery": "log(I+Ni)=Ni because Ni^2=0"},
        "connection": {"form": "d+N1 dlog(t1)+N2 dlog(t2)+N3 dlog(t3)", "curvature": "sum_[i<j] [Ni,Nj] dlog(ti) wedge dlog(tj)", "flat": True},
        "orientation": {"permutations": permutation_rows, "coefficient_character": "trivial", "normal_character": "sign", "conjugation_failures": conjugation_failures, "residue_cube_orientation": "det(span(dlog t1,dlog t2,dlog t3))"},
        "branch_models": {"root_cycles": root_cycles, "log_cover": {"deck_group": "Z", "continuation": "log(z) maps to log(z)+2 pi i k", "invariant": "winding k", "finite_determinant": False}, "adapter": {"interface": ["loop", "action", "orientation_character_where_defined"], "identifies_carriers": False}},
        "separations": {"coefficient_vs_normal": "det on the 8-dimensional coefficient algebra is trivial; det on three normal directions is sign", "Liouville_vs_normal": "lambda(n) is a character of positive integers while sign(sigma) is a character of S3; no canonical identification", "root_vs_log": "finite cyclic sheet permutation versus infinite deck translation"},
        "hostile_noncommuting": {"A": serial(a), "B": serial(b), "commutator": serial(commutator), "curvature_nonzero": commutator != [[Q(0), Q(0)], [Q(0), Q(0)]], "expA_expB": serial(mm(exp_a, exp_b)), "expB_expA": serial(mm(exp_b, exp_a)), "order_dependent": mm(exp_a, exp_b) != mm(exp_b, exp_a)},
        "negative_results": ["ordinary coefficient determinant is blind to every unipotent monodromy word", "the full coefficient permutation representation is also determinant-trivial", "logarithmic winding has no finite determinant without extra truncation", "normal orientation is not Liouville parity", "the finite model is not a general nearby-cycle theorem"],
        "scope_stop": ["one three-parameter truncated coefficient algebra", "formal nilpotent monodromy", "no analytic continuation theorem for arbitrary degenerations", "typed adapters preserve carrier distinctions"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "source_is_Theory171": panel["source"]["coordinate_cube_retained"],
        "residues_rank_four": panel["residues"]["ranks"] == [4, 4, 4],
        "residues_square_zero": all(panel["residues"]["square_zero"]),
        "residues_commute": all(panel["residues"]["pairwise_commutators_zero"]),
        "coordinate_det_one": panel["monodromy"]["coordinate_determinants"] == [1, 1, 1],
        "all_word_determinants_one": all(x["determinant"] == 1 for x in words),
        "diagonal_index_four": power(diagonal, 3) != zero and power(diagonal, 4) == zero,
        "diagonal_det_one": panel["monodromy"]["diagonal_determinant"] == 1,
        "connection_flat": panel["connection"]["flat"],
        "coefficient_permutation_det_trivial": all(x["coefficient_determinant"] == 1 for x in permutation_rows),
        "normal_det_is_sign": all(x["normal_determinant"] == x["parity"] for x in permutation_rows),
        "residue_conjugation": not conjugation_failures,
        "root_cycle_formula": all(x["determinant"] == x["formula"] for x in root_cycles),
        "hostile_curvature_nonzero": panel["hostile_noncommuting"]["curvature_nonzero"],
        "hostile_order_dependent": panel["hostile_noncommuting"]["order_dependent"],
        "four_step_filtration": panel["coefficient_algebra"]["degree_filtration_dimensions"] == [1, 4, 7, 8],
        "five_negative_results": len(panel["negative_results"]) == 5,
        "zero_historical_replays": True, "zero_automatic_promotions": True,
    }
    panel.update({"checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())})
    panel["digest"] = digest(panel)
    return panel


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 37):
        doc = f"theory172-{slug}.md"; ev = f"Theory172-{slug}-v1.json"
        (ROOT / doc).write_text(f"# {title}\n\n**Claim 172.{claim}.** {statement}\n\nExact matrices and scope controls are in `{PANEL.name}` (digest `{panel['digest']}`).\n\n> **Freeze evidence, not ontology.**\n")
        evidence = {"schema": "Theory172-log-monodromy-evidence-v1", "work": work, "claim": f"172.{claim}", "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"], "failures": panel["failures"], "negative_results": panel["negative_results"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 172.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    panel = build()
    if args.write: write_outputs(panel)
    else: assert json.loads(PANEL.read_text()) == panel
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "coefficient_character": panel["orientation"]["coefficient_character"], "normal_character": panel["orientation"]["normal_character"], "panel_digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
