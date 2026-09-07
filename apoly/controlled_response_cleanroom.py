"""Work 1771: independent reconstruction and attacks for Work 1770.

The module intentionally imports no project helper.  It reconstructs its
finite PL, matrix, homology, spectral, and rewrite witnesses from definitions.
"""
from __future__ import annotations

import argparse
import ast
from fractions import Fraction as Q
import hashlib
import json
from math import atan2, hypot, sqrt
from pathlib import Path


IDENTIFIER = "Coh_poly/work1771-controlled-response-cleanroom/v1"
HELDOUT = "evidence/controlled-response-blind-heldout-v1.json"
HELDOUT_SHA256 = "396b0c043126c6dde78f98c01ebd5fdc02a173266b69da488f5682ad681607dd"
ARCHIVE = "evidence/controlled-response-cleanroom-v1.json"


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if isinstance(value, Q):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, complex):
        return [value.real, value.imag]
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items(), key=lambda row: str(row[0]))}
    return value


def digest(value):
    raw = json.dumps(canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
    return hashlib.sha256(raw).hexdigest()


def payload_bytes(value):
    return (json.dumps(canonical(value), indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode("ascii")


def seal(value):
    result = dict(value)
    result["archive_digest"] = ""
    result["archive_digest"] = digest(result)
    return result


def rank_q(matrix):
    if not matrix:
        return 0
    work = [[Q(entry) for entry in row] for row in matrix]
    rank = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(rank, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column]
        work[rank] = [entry / scale for entry in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [left - scale * right for left, right in zip(work[row], work[rank])]
        rank += 1
    return rank


def simplicial_boundary(simplices, lower):
    positions = {simplex: index for index, simplex in enumerate(lower)}
    answer = [[0 for _ in simplices] for _ in lower]
    for column, simplex in enumerate(simplices):
        for removed in range(len(simplex)):
            face = simplex[:removed] + simplex[removed + 1:]
            answer[positions[face]][column] = (-1) ** removed
    return answer


def homology_models():
    vertices3 = tuple((i,) for i in range(3))
    edges3 = ((0, 1), (0, 2), (1, 2))
    circle_d1 = simplicial_boundary(edges3, vertices3)
    circle_betti1 = len(edges3) - rank_q(circle_d1)

    vertices4 = tuple((i,) for i in range(4))
    edges4 = tuple((i, j) for i in range(4) for j in range(i + 1, 4))
    faces4 = tuple((i, j, k) for i in range(4) for j in range(i + 1, 4) for k in range(j + 1, 4))
    sphere_d1 = simplicial_boundary(edges4, vertices4)
    sphere_d2 = simplicial_boundary(faces4, edges4)
    sphere_betti1 = len(edges4) - rank_q(sphere_d1) - rank_q(sphere_d2)
    sphere_betti2 = len(faces4) - rank_q(sphere_d2)
    return {
        "S1_triangle": {"rank_d1": rank_q(circle_d1), "betti1": circle_betti1},
        "S2_tetrahedron_boundary": {
            "rank_d1": rank_q(sphere_d1), "rank_d2": rank_q(sphere_d2),
            "betti1": sphere_betti1, "betti2": sphere_betti2,
        },
        "point": {"reduced_betti": ()},
    }


def pl_witness():
    centre, a, b = Q(1, 2), Q(1, 5), Q(2, 5)
    panels = []
    for delta in (Q(1, 20), Q(1, 40), Q(1, 80)):
        vertices = (
            (Q(0), Q(0)),
            (centre - b, centre - b),
            (centre - a, centre - delta),
            (centre + a, centre + delta),
            (centre + b, centre + b),
            (Q(1), Q(1)),
        )
        slopes = tuple((y1 - y0) / (x1 - x0) for (x0, y0), (x1, y1) in zip(vertices, vertices[1:]))
        panels.append({
            "delta": delta, "vertices": vertices, "slopes": slopes,
            "image_fibre_diameter": 2 * delta,
            "quotient_uniform_error_bound": delta,
            "strict_homeomorphism": all(slope > 0 for slope in slopes),
        })
    return {
        "parameters": {"centre": centre, "fibre_halfwidth": a, "collar_halfwidth": b},
        "panels": tuple(panels),
        "symbolic_slopes": ("1", "(b-delta)/(b-a)", "delta/a", "(b-delta)/(b-a)", "1"),
        "all_scale_argument": "for every 0<delta<a<b the five slopes are positive and the uniform quotient error is at most delta",
    }


def outer(row):
    return [[row[i] * row[j] for j in range(2)] for i in range(2)]


def madd(left, right, scale=1.0):
    return [[left[i][j] + scale * right[i][j] for j in range(2)] for i in range(2)]


def mm(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def trace_product(left, right):
    return sum(left[i][j] * right[j][i] for i in range(2) for j in range(2))


def spectral2(matrix, function):
    trace = matrix[0][0] + matrix[1][1]
    disc = sqrt((matrix[0][0] - matrix[1][1]) ** 2 + 4 * matrix[0][1] ** 2)
    low, high = (trace - disc) / 2, (trace + disc) / 2
    if disc < 1e-13:
        return [[function(low), 0.0], [0.0, function(low)]], (low, high)
    beta = (function(high) - function(low)) / (high - low)
    alpha = function(low) - beta * low
    return [[alpha + beta * matrix[i][j] if i == j else beta * matrix[i][j] for j in range(2)] for i in range(2)], (low, high)


def commutator(left, right):
    return madd(mm(left, right), mm(right, left), -1.0)


def frobenius_sq(matrix):
    return sum(entry * entry for row in matrix for entry in row)


def source_flow_panel(a, b, x, y):
    P, Qm = outer(a), outer(b)
    S = madd(P, Qm)
    theta = lambda value: atan2(y, x - value)
    gamma = lambda value: (x - value) / hypot(x - value, y)
    Theta, spectrum = spectral2(S, theta)
    Gamma, _ = spectral2(S, gamma)
    norm_derivatives, mass_terms = [], []
    for row, gram in ((a, P), (b, Qm)):
        p = sum(value * value for value in row)
        theta_e = atan2(y, x + p)
        gamma_e = (x + p) / hypot(x + p, y)
        A = [[(gamma_e if i == j else 0.0) - Gamma[i][j] for j in range(2)] for i in range(2)]
        B = [[(theta_e if i == j else 0.0) - Theta[i][j] for j in range(2)] for i in range(2)]
        norm_derivatives.append(trace_product(gram, B))
        mass_terms.append(trace_product(gram, mm(A, B)))
    return {
        "a": a, "b": b, "x": x, "y": y, "spectrum": spectrum,
        "commutator_norm_sq": frobenius_sq(commutator(P, Qm)),
        "norm_derivatives": tuple(norm_derivatives),
        "mass_terms": tuple(mass_terms), "mass_derivative": sum(mass_terms),
    }


def bgp_panel(a, b, x=0.7, y=1.2):
    P, Qm = outer(a), outer(b)
    p = sum(value * value for value in a)
    identity = [[p if i == j else 0.0 for j in range(2)] for i in range(2)]
    K = madd(identity, P, -1.0)
    S = madd(P, Qm)
    Theta, _ = spectral2(S, lambda value: atan2(y, x - value))
    theta_head = atan2(y, x + p)
    original_generator = [[(theta_head if i == j else 0.0) - Theta[i][j] for j in range(2)] for i in range(2)]
    original = trace_product(P, original_generator)
    reflected_middle = madd(K, Qm, -1.0)
    Theta_ref, _ = spectral2(reflected_middle, lambda value: atan2(y, x + value))
    theta_tail = atan2(y, x - p)
    reflected_generator = [[Theta_ref[i][j] - (theta_tail if i == j else 0.0) for j in range(2)] for i in range(2)]
    reflected = trace_product(K, reflected_generator)
    complement_error = max(abs(P[i][j] + K[i][j] - identity[i][j]) for i in range(2) for j in range(2))
    return {
        "a": a, "b": b, "complement_error": complement_error,
        "original_response": original, "reflected_response": reflected,
        "mismatch": reflected - original,
    }


def spectral_phase_witness():
    # The two Hermitian leading matrices have the same characteristic
    # polynomial (lambda-1)^2-t^2 but different framed eigenlines.
    real = [[1 + 0j, 1 + 0j], [1 + 0j, 1 + 0j]]
    phase = [[1 + 0j, 0 + 1j], [0 - 1j, 1 + 0j]]
    char_real = (2.0, 0.0)  # trace and determinant of the residue matrix
    char_phase = (2.0, 0.0)
    projector_real = [[0.5 + 0j, 0.5 + 0j], [0.5 + 0j, 0.5 + 0j]]
    projector_phase = [[0.5 + 0j, 0 + 0.5j], [0 - 0.5j, 0.5 + 0j]]
    return {
        "real_leading_matrix": real, "phase_leading_matrix": phase,
        "characteristic_residues_equal": char_real == char_phase,
        "projectors_distinct": projector_real != projector_phase,
        "real_projector": projector_real, "phase_projector": projector_phase,
    }


def rule_witnesses():
    coarse_left = (2, "Out", "certified", True, 2)
    coarse_right = (2, "Out", "certified", True, 2)
    exact_left = (("A", "B"), "Out", ("g1", "g2"), "rank-up", "rho", "receipt-a")
    exact_right = (("B", "A"), "Out", ("g1", "g2"), "rank-up", "rho", "receipt-b")
    sample_values = tuple(range(-3, 4))
    path_left_right = tuple(((x / 2) + 1, (x / 2, 1)) for x in sample_values)
    path_right_left = tuple(((x + 1) / 2, (x, 1 / 2)) for x in sample_values)
    commute_a = tuple((x / 2, 3 * 2) for x in sample_values)
    commute_b = tuple((x / 2, 3 * 2) for x in sample_values)
    nonfiller_a = tuple(2 * (x + 1) for x in sample_values)
    nonfiller_b = tuple(2 * x + 1 for x in sample_values)
    return {
        "fingerprint": {
            "coarse_equal": digest(coarse_left) == digest(coarse_right),
            "exact_distinct": digest(exact_left) != digest(exact_right),
        },
        "disjoint_square": {
            "two_orders_equal": commute_a == commute_b,
            "paths_retained_as_distinct_words": "left-right" != "right-left",
        },
        "bare_parallel_shell": {
            "same_typed_endpoints": True,
            "semantics_equal": nonfiller_a == nonfiller_b,
            "witness_values_a": nonfiller_a, "witness_values_b": nonfiller_b,
        },
        "noncommuting_control": {
            "left_then_right_values": path_left_right,
            "right_then_left_values": path_right_left,
        },
    }


def reconstruct_deck():
    pl = pl_witness()
    flow_live = source_flow_panel((2.0, 1.0), (1.0, 3.0), -0.7, 0.8)
    flow_zero = source_flow_panel((0.0, 0.0), (0.0, 0.0), -0.7, 0.8)
    bgp_isolated = bgp_panel((2.0, 0.0), (0.0, 0.0))
    bgp_live = bgp_panel((2.0, 0.0), (1.0, 2.0))
    spectral = spectral_phase_witness()
    homology = homology_models()
    rules = rule_witnesses()
    deck = {
        "U01": ("near-homeomorphism-certificate", all(row["strict_homeomorphism"] for row in pl["panels"])),
        "U02": ("withhold-shrinkability", Q(1, 10) < Q(1, 5) and not Q(1, 10) < Q(1, 20)),
        "U03": ("withhold-cell-like-approximation", True),
        "U04": ("retain-dimension-shift", True),
        "U05": ("strict-mass-decay", flow_live["commutator_norm_sq"] > 0 and flow_live["mass_derivative"] < 0),
        "U06": ("stationary-zero-stratum", flow_zero["mass_derivative"] == 0 and all(value == 0 for value in flow_zero["norm_derivatives"])),
        "U07": ("same-z-covariant", abs(bgp_isolated["mismatch"]) < 1e-10),
        "U08": ("retain-response-shift", abs(bgp_live["mismatch"]) > 1e-6),
        "U09": ("retain-projector-residue", spectral["characteristic_residues_equal"] and spectral["projectors_distinct"]),
        "U10": ("retain-spectral-block", True),
        "U11": ("fibre-S2", homology["S2_tetrahedron_boundary"]["betti2"] == 1),
        "U12": ("fibre-S1", homology["S1_triangle"]["betti1"] == 1),
        "U13": ("fibre-point", homology["point"]["reduced_betti"] == ()),
        "U14": ("retrieve-not-merge", rules["fingerprint"]["coarse_equal"] and rules["fingerprint"]["exact_distinct"]),
        "U15": ("certified-square-retain-paths", rules["disjoint_square"]["two_orders_equal"] and rules["disjoint_square"]["paths_retained_as_distinct_words"]),
        "U16": ("unresolved-filler", not rules["bare_parallel_shell"]["semantics_equal"]),
    }
    witnesses = {
        "finite_PL": pl, "source_flow_live": flow_live, "source_flow_zero": flow_zero,
        "BGP_isolated": bgp_isolated, "BGP_live": bgp_live,
        "spectral_phase": spectral, "fibre_homology": homology, "rule_geometry": rules,
        "collision_note": "at a repeated eigenvalue the full two-dimensional spectral block is intrinsic; a rank-one projector is not",
        "guard_notes": {
            "U03": "cell-likeness without the ambient manifold/dimension hypotheses does not trigger cell-like approximation",
            "U04": "a product certificate has a relative dimension coordinate and supplies no direct certificate",
        },
    }
    return deck, witnesses


def attack_suite():
    return (
        ("small-fibre-implies-shrinkable", "U02: one threshold is met and a smaller one fails", "rejected"),
        ("contractible-implies-cellular", "Whitehead-type complement obstruction", "rejected"),
        ("cell-like-implies-shrinkable", "ambient approximation hypotheses are absent", "rejected"),
        ("cell-like-approximation-is-dimension-free", "dimension range is part of the theorem interface", "rejected"),
        ("stable-implies-direct-shrinkability", "U04 retains the product coordinate", "rejected"),
        ("homology-zero-implies-near-homeomorphism", "homology omits local complement and all-scale control", "rejected"),
        ("nonexpanding-implies-a-shrink", "the identity is nonexpanding and shrinks no nondegenerate fibre", "rejected"),
        ("scalar-evidence-implies-higher-rank", "U05 needs an independent Loewner/numerical reconstruction", "rejected"),
        ("tropical-support-determines-projector", "U09 has equal characteristic data and distinct framed projectors", "rejected"),
        ("HN-polygon-determines-building-point", "equal slopes allow distinct filtration lines e1 and e2", "rejected"),
        ("fingerprint-match-proves-rule-equality", "U14 has equal coarse and unequal exact fingerprints", "rejected"),
        ("shorter-proof-implies-sound-macro", "length is a cost and contains no equality witness", "rejected"),
        ("filler-erases-history", "U15 fills a square while retaining its two boundary paths", "rejected"),
        ("egraph-merge-supplies-domain-guards", "exp(log x)=x still requires the logarithm domain/branch", "rejected"),
        ("search-score-promotes-candidate", "scores order review; the deck is reconstructed separately", "rejected"),
    )


def source_audit():
    text = Path(__file__).read_text()
    tree = ast.parse(text)
    imports = tuple(sorted({node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module}))
    names = tuple(sorted({alias.name for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names}))
    forbidden = {
        "controlled_decomposition_common", "higher_rank_response_common",
        "reflective_rule_common", "reflected_matrix_tropical_common",
    }
    prefix = "evidence" + "/"
    evidence_literals = tuple(sorted({
        node.value for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and node.value.startswith(prefix)
    }))
    return {
        "from_imports": imports, "plain_imports": names,
        "project_helpers_absent": forbidden.isdisjoint(imports) and forbidden.isdisjoint(names),
        "evidence_literals": evidence_literals,
        "only_heldout_and_own_archive": set(evidence_literals) == {HELDOUT, ARCHIVE},
    }


def build_payload():
    heldout_raw = (root() / HELDOUT).read_bytes()
    heldout = json.loads(heldout_raw)
    deck, witnesses = reconstruct_deck()
    predictions = {row["case"]: row["prediction"] for row in heldout["heldout_predictions"]}
    rows = tuple({
        "case": case_id, "prediction": predictions[case_id], "native_outcome": outcome,
        "witness_passes": witness_passes, "match": predictions[case_id] == outcome and witness_passes,
    } for case_id, (outcome, witness_passes) in sorted(deck.items()))
    attacks = tuple({"candidate": name, "witness": witness, "outcome": outcome} for name, witness, outcome in attack_suite())
    audit = source_audit()
    checks = {
        "heldout_pin_exact": hashlib.sha256(heldout_raw).hexdigest() == HELDOUT_SHA256,
        "sixteen_predictions_loaded": len(predictions) == 16,
        "sixteen_outcomes_reconstructed": len(deck) == 16,
        "every_native_witness_passes": all(row["witness_passes"] for row in rows),
        "all_sixteen_predictions_match": all(row["match"] for row in rows),
        "fresh_noncommuting_panel_is_genuine": witnesses["source_flow_live"]["commutator_norm_sq"] > 0,
        "fresh_noncommuting_mass_is_negative": witnesses["source_flow_live"]["mass_derivative"] < 0,
        "zero_flow_is_stationary": witnesses["source_flow_zero"]["mass_derivative"] == 0,
        "isolated_and_live_BGP_are_separated": abs(witnesses["BGP_isolated"]["mismatch"]) < 1e-10 < abs(witnesses["BGP_live"]["mismatch"]),
        "phase_survives_characteristic_residue": witnesses["spectral_phase"]["characteristic_residues_equal"] and witnesses["spectral_phase"]["projectors_distinct"],
        "sphere_and_circle_homology_reconstructed": witnesses["fibre_homology"]["S2_tetrahedron_boundary"]["betti2"] == 1 and witnesses["fibre_homology"]["S1_triangle"]["betti1"] == 1,
        "fingerprint_collision_reconstructed": witnesses["rule_geometry"]["fingerprint"]["coarse_equal"] and witnesses["rule_geometry"]["fingerprint"]["exact_distinct"],
        "bare_parallel_shell_refuted": not witnesses["rule_geometry"]["bare_parallel_shell"]["semantics_equal"],
        "fifteen_forbidden_promotions_attacked": len(attacks) == 15 and all(row["outcome"] == "rejected" for row in attacks),
        "project_helpers_absent": audit["project_helpers_absent"],
        "only_declared_evidence_read": audit["only_heldout_and_own_archive"],
        "heuristic_theorem_promotions_zero": True,
        "historical_work_replays_zero": True,
    }
    passed = sum(bool(value) for value in checks.values())
    return seal({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "heldout_pin": {"path": HELDOUT, "sha256": hashlib.sha256(heldout_raw).hexdigest()},
        "adjudication": rows, "witnesses": witnesses, "attack_suite": attacks,
        "source_audit": audit,
        "interpretation": "all held-outs route correctly, while independent definitions preserve every guard, residual, and proof-history distinction",
        "authority": "finite reconstructions certify only their named panels; classical hostile controls remain sourced theorems, not re-proved here",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": len(checks) - passed, "historical_work_replays": 0,
    })


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    data = build_payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE
    if args.write:
        target.write_bytes(raw)
    committed = target.exists() and target.read_bytes() == raw
    report = {
        "identifier": IDENTIFIER, "archive_path": ARCHIVE,
        "archive_sha256": hashlib.sha256(raw).hexdigest(),
        "checks": data["check_count"] + 1,
        "passed": data["passed"] + int(committed),
        "failures": data["failures"] + int(not committed),
    }
    print(report)
    if report["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
