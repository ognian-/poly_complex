"""Independent exact local controls; these do not discharge benchmark targets."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json

BASE = Path(__file__).resolve().parent


def matrix(rows):
    return tuple(tuple(Q(v) for v in row) for row in rows)


def mm(a, b):
    assert len(a[0]) == len(b)
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def det2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def serial(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, tuple):
        return [serial(x) for x in value]
    if isinstance(value, list):
        return [serial(x) for x in value]
    if isinstance(value, dict):
        return {k: serial(v) for k, v in value.items()}
    return value


def main():
    freeze = (BASE / "questions-v1.json").read_bytes()
    seal = json.loads((BASE / "question-seal-v1.json").read_text())
    assert hashlib.sha256(freeze).hexdigest() == seal["sha256"]
    rows = []

    # P1: sum of rational point coefficients is the coefficient of h.
    cycle = (Q(1, 2), Q(1, 3), Q(1, 6))
    image = (sum(cycle), Q(0))  # Q(sqrt(2)) = Q + Q sqrt(2).
    irrational_target = (Q(0), Q(1))
    negative_cycle = (Q(-1),)
    positive_pass = image == (Q(1), Q(0)) and all(c >= 0 for c in cycle)
    coefficient_hostile_rejected = irrational_target[1] != 0
    effective_hostile_rejected = sum(negative_cycle) < 0
    assert positive_pass and coefficient_hostile_rejected and effective_hostile_rejected
    rows.append({"client_id": "classical-hodge", "model": "CH^1(P1)_Q -> H^2(P1,Q), [P] -> h",
                 "positive_cycle_coefficients": cycle, "positive_class_in_Q_sqrt2_coordinates": image,
                 "hostile_positive_irrational_class": irrational_target,
                 "positive_pass": positive_pass, "coefficient_hostile_rejected": coefficient_hostile_rejected,
                 "negative_degree": sum(negative_cycle), "effective_hostile_rejected": effective_hostile_rejected,
                 "limitation": "One rational codimension-one projective-line receiver, no arbitrary variety or global span."})

    # Same underlying R2, with its fixed standard complex structure.
    ident = matrix([[1, 0], [0, 1]])
    response = matrix([[1, Q(1, 2)], [Q(1, 2), 1]])
    j = matrix([[0, -1], [1, 0]])
    spd_i = ident[0][0] > 0 and det2(ident) > 0
    spd_r = response[0][0] > 0 and det2(response) > 0
    equal_diagonal = all(ident[i][i] == response[i][i] for i in range(2))
    distinct_full_response = ident != response
    positive_pass = mm(ident, j) == mm(j, ident)
    naturality_hostile_rejected = mm(response, j) != mm(j, response)
    assert spd_i and spd_r and equal_diagonal and distinct_full_response and positive_pass and naturality_hostile_rejected
    rows.append({"client_id": "categorical-kahler", "model": "Complex-linear endomorphisms of the fixed real plane (R2,J)",
                 "identity_response": ident, "hostile_response": response, "complex_structure": j,
                 "positive_definite": [spd_i, spd_r], "determinants": [det2(ident), det2(response)],
                 "equal_diagonal": equal_diagonal, "distinct_full_response": distinct_full_response,
                 "positive_pass": positive_pass, "RJ": mm(response, j), "JR": mm(j, response),
                 "naturality_hostile_rejected": naturality_hostile_rejected,
                 "limitation": "Exact linear same-carrier separator; no nonlinear or categorical Kahler construction."})

    # Augmented chain complex of an oriented interval with endpoint reversal.
    d = matrix([[-1], [1]])
    epsilon = matrix([[1, 1]])
    g0 = matrix([[0, 1], [1, 0]])
    g1 = matrix([[-1]])
    f0 = matrix([[1, 1], [0, 0]])
    f1 = matrix([[0]])
    i1 = matrix([[1]])
    action_is_chain = mm(g0, d) == mm(d, g1)
    positive_pass = mm(ident, d) == mm(d, i1) and mm(g0, ident) == mm(ident, g0) and mm(g1, i1) == mm(i1, g1)
    hostile_is_augmented_chain_map = mm(f0, d) == mm(d, f1) and mm(epsilon, f0) == epsilon
    equivariance_hostile_rejected = mm(g0, f0) != mm(f0, g0)
    fixed_stabilizers = [sum(1 for g in range(2) if x == x) for x in range(1)]
    free_stabilizers = [sum(1 for g in range(2) if (x + g) % 2 == x) for x in range(2)]
    assert action_is_chain and positive_pass and hostile_is_augmented_chain_map and equivariance_hostile_rejected
    assert fixed_stabilizers == [2] and free_stabilizers == [1, 1]
    rows.append({"client_id": "discrete-lie", "model": "C2 action on the oriented interval chain complex over Q",
                 "boundary": d, "augmentation": epsilon, "actions": [g0, g1], "action_is_chain": action_is_chain,
                 "positive_pass": positive_pass, "hostile_chain_map": [f0, f1],
                 "hostile_is_augmented_chain_map": hostile_is_augmented_chain_map,
                 "g0f0": mm(g0, f0), "f0g0": mm(f0, g0), "equivariance_hostile_rejected": equivariance_hostile_rejected,
                 "one_orbit_each_but_stabilizers": {"fixed_point": fixed_stabilizers, "free_two_points": free_stabilizers},
                 "limitation": "Finite chain and isotropy tests; no measurable boundary, global building, or rigidity theorem."})

    # Finite-free tensor/product positive control: coordinate transposition.
    original = ((1, -2, 7, 0, 4), (3, 5, -1, 8, 2))
    assembled = tuple(zip(*original))
    recovered = tuple(zip(*assembled))
    positive_pass = recovered == original
    finite_prefix_controls = []
    for n in range(1, 17):
        denominator = 2 ** n
        integral = [Q(denominator, 2 ** k) for k in range(1, n + 1)]
        assert all(v.denominator == 1 for v in integral)
        finite_prefix_controls.append({"length": n, "common_denominator": denominator})
    hostile_controls = []
    for denominator in range(1, 257):
        rest, valuation = denominator, 0
        while rest % 2 == 0:
            rest //= 2
            valuation += 1
        n = valuation + 1
        witness = Q(denominator, 2 ** n)
        assert witness.denominator == 2
        hostile_controls.append({"denominator": denominator, "index": n, "nonintegral_value": witness})
    assert positive_pass
    rows.append({"client_id": "condensed-perfectoid", "model": "Ordinary abelian groups, tensor with Q and countable products",
                 "positive_rank_two_input": original, "positive_reindexed_output": assembled, "positive_pass": positive_pass,
                 "finite_prefix_controls": finite_prefix_controls, "hostile_denominator_controls": hostile_controls,
                 "infinite_argument": "Every finite sum in (product Z) tensor Q has a common denominator d. At n=v2(d)+1, d/2^n has denominator 2, so (2^-n) is not in its image in product Q. This is a proof for every nonzero d, not an extrapolation from the enumerated 1..256 controls.",
                 "limitation": "Ordinary tensor-product obstruction, not a condensed/solid or perfectoid no-go theorem."})
    result = {"schema": "Theory392StrictBlindExactLocalGuards-v1", "question_sha256": seal["sha256"],
              "automatic_promotions": 0, "authority": "independent exact local computations, with elementary derivations in local-mathematics-v1.md",
              "status": "PASS", "clients": rows, "benchmark_hard_discharges": 0, "native_atlas_execution": False}
    output = BASE / "exact-guards-v1.json"
    encoded = json.dumps(serial(result), indent=2, sort_keys=True) + "\n"
    if output.exists():
        assert output.read_text() == encoded, "Existing evidence changed; use a new append-only version."
    else:
        with output.open("x") as stream:
            stream.write(encoded)
    print(json.dumps({"status": "PASS", "clients": len(rows), "benchmark_hard_discharges": 0, "automatic_promotions": 0}))


if __name__ == "__main__":
    main()
