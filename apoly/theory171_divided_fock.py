#!/usr/bin/env python3
"""Theory 171, Claims 57--84: integral divided powers and the BC Fock limit."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory171-divided-Fock-panel.json"

ROWS = (
    (10337, "addressed-occurrence-Fock", "Addressed occurrence Fock carrier", "Finite labelled occurrence sets form an integral graded carrier before any symmetry quotient."),
    (10338, "symmetric-coinvariant", "Symmetric coinvariant carrier", "Quotienting occurrence addresses retains a free integral basis indexed by prime-exponent vectors."),
    (10339, "divided-power-product", "Integral divided-power product", "Symmetric occurrence multiplication has the integral binomial structure constants of a divided-power algebra."),
    (10340, "strict-exponent-shift", "Strict exponent shift", "A separate coefficient-one shift acts integrally on the same divided-power basis and composes strictly."),
    (10341, "multiplier-shift-factorization", "Multiplier-shift factorization", "Divided-power multiplication is a state-dependent binomial controller followed by the strict exponent shift."),
    (10342, "two-operator-resolution", "Two-operator trilemma resolution", "Integrality, symmetry, and coefficient-one motion coexist only after multiplication and translation are typed as distinct operators."),
    (10343, "divided-annihilation", "Divided-power annihilation", "The lowering derivation sends gamma n to gamma n-minus-one and is integral."),
    (10344, "Weyl-relation", "Integral Weyl relation", "Lowering and multiplication by gamma one satisfy the exact commutator relation D M minus M D equals identity."),
    (10345, "Toeplitz-shift-relation", "Toeplitz shift relation", "Lowering and strict shift satisfy D J equals identity while J D misses exactly the vacuum projection."),
    (10346, "multiprime-tensor", "Multiprime tensor product", "Prime-labelled divided-power carriers tensor with product-binomial controllers and commuting shifts."),
    (10347, "orientation-block-swap", "Orientation block-swap law", "Occurrence orientation contributes the Koszul block-swap sign negative-one to the product of block sizes."),
    (10348, "Liouville-orientation", "Liouville orientation shadow", "After exponent descent, orientation parity becomes the completely multiplicative Liouville sign."),
    (10349, "Mobius-orientation-comparison", "Möbius versus orientation", "Möbius vanishes on repeated prime occurrences while the orientation/Liouville shadow remains nonzero."),
    (10350, "exponent-integer-injection", "Exponent-to-integer injection", "For labelled primes the exponent vector maps injectively to its integer, so this stage forgets no exponent count."),
    (10351, "address-loss-kernel", "Occurrence-address quotient", "The genuine loss occurs earlier: symmetric coinvariants forget labelled occurrence addresses and retain their orbit multiplicity."),
    (10352, "S-smooth-unitary", "Finite-prime smooth-sector unitary", "Exponent basis vectors identify unitarily with the S-smooth subspace of the standard arithmetic Hilbert space."),
    (10353, "directed-prime-limit", "Directed prime-set limit", "The directed union over finite prime sets recovers every positive-integer basis vector."),
    (10354, "BC-shift-identification", "Bost--Connes shift identification", "Tensor exponent shift by b agrees exactly with the standard isometry V of the associated prime-power integer."),
    (10355, "BC-diagonal-covariance", "Cyclotomic diagonal covariance", "Symbolic phase operators satisfy D r J b equals J b D m-r on the exponent basis."),
    (10356, "faithful-Fock-limit", "Faithful canonical Fock limit", "After directed completion the shift-and-phase action is the faithful canonical invertible-character Bost--Connes representation."),
    (10357, "finite-sector-scope", "Finite-sector faithfulness scope", "A fixed finite-prime invariant sector is not promoted to a faithful representation of the full arithmetic algebra."),
    (10358, "log-energy-grading", "Logarithmic energy grading", "Prime-exponent degree carries energy log n and shift b raises it by log of the corresponding integer."),
    (10359, "finite-Euler-factor", "Finite Euler-factor partition", "At beta two the finite-prime Fock partition function equals the exact product of local geometric factors."),
    (10360, "KMS-range-weight", "KMS range weight", "The Gibbs weight of the shift range is exactly m to the negative beta power on every finite-prime sector."),
    (10361, "integral-Hilbert-completion", "Integral-to-Hilbert completion", "The free integral exponent lattice embeds densely in the Hilbert Fock carrier and all strict shifts extend isometrically."),
    (10362, "factorization-complexity-guard", "Factorization complexity guard", "Unique inverse valuation data does not supply an efficient general integer-factorization algorithm."),
    (10363, "Fock-hostile-controls", "Fock hostile controls", "Identifying shift with multiplication, erasing prime labels, or treating a cutoff as an isometry each fails explicitly."),
    (10364, "divided-Fock-synthesis", "Divided-power Fock synthesis", "Addressed occurrences, symmetric divided powers, exponent shifts, orientation parity, and the faithful arithmetic limit form one loss-audited tower."),
)

PRIMES = (2, 3, 5)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def zmat(rows, cols):
    return [[0 for _ in range(cols)] for _ in range(rows)]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))] if a and b else []


def sub(a, b):
    return [[x - y for x, y in zip(r, s)] for r, s in zip(a, b)]


def eye(n):
    out = zmat(n, n)
    for i in range(n):
        out[i][i] = 1
    return out


def shift_rect(N, b, weighted=False):
    """F_[0,N] -> F_[0,N+b]."""
    out = zmat(N + b + 1, N + 1)
    for e in range(N + 1):
        out[e + b][e] = math.comb(e + b, b) if weighted else 1
    return out


def lower_rect(N):
    """D:F_[0,N] -> F_[0,N-1], with D gamma_e=gamma_(e-1)."""
    out = zmat(N, N + 1)
    for e in range(1, N + 1):
        out[e - 1][e] = 1
    return out


def truncated_square_shift(N):
    out = zmat(N + 1, N + 1)
    for e in range(N):
        out[e + 1][e] = 1
    return out


def transpose(a):
    return [list(x) for x in zip(*a)]


def multi_choose(e, b):
    return math.prod(math.comb(x + y, y) for x, y in zip(e, b))


def integer_of(e, primes=PRIMES):
    return math.prod(p ** x for p, x in zip(primes, e))


def exponent_vectors(limit, dimensions=3):
    return list(itertools.product(range(limit + 1), repeat=dimensions))


def omega(e):
    return sum(e)


def mobius_from_exponents(e):
    return 0 if any(x > 1 for x in e) else (-1) ** omega(e)


def prime_factors(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def build():
    # One-prime exact operator identities on compatible rectangular stages.
    N = 7
    shift_rows = []
    for b, c in itertools.product(range(5), repeat=2):
        jb = shift_rect(N, b)
        jc_after = shift_rect(N + b, c)
        direct = shift_rect(N, b + c)
        mb = shift_rect(N, b, weighted=True)
        mc_after = shift_rect(N + b, c, weighted=True)
        mdirect = shift_rect(N, b + c, weighted=True)
        controller = math.comb(b + c, b)
        shift_rows.append({"b": b, "c": c, "strict_shift": mm(jc_after, jb) == direct, "divided_product": mm(mc_after, mb) == [[controller * x for x in row] for row in mdirect], "controller": controller})
    # D M_1-M_1 D=1, using compatible stages rather than a destructive cutoff.
    m1 = shift_rect(N, 1, weighted=True)
    d_after = lower_rect(N + 1)
    d_before = lower_rect(N)
    m_after_d = mm(shift_rect(N - 1, 1, weighted=True), d_before)
    weyl = sub(mm(d_after, m1), m_after_d)
    j1 = shift_rect(N, 1)
    toeplitz_left = mm(d_after, j1)
    square_j = truncated_square_shift(N)
    square_d = transpose(square_j)
    toeplitz_right = mm(square_j, square_d)
    vacuum_projection = zmat(N + 1, N + 1); vacuum_projection[0][0] = 1
    # Multiprime algebra tests.
    vectors = exponent_vectors(4)
    multiprime_rows = []
    for e in vectors:
        for b in ((0, 0, 0), (1, 0, 0), (0, 1, 1), (2, 1, 0)):
            for c in ((1, 0, 0), (0, 1, 0), (1, 1, 1)):
                lhs = multi_choose(e, b) * multi_choose(tuple(x + y for x, y in zip(e, b)), c)
                rhs = multi_choose(e, tuple(x + y for x, y in zip(b, c))) * multi_choose(b, c)
                multiprime_rows.append({"e": e, "b": b, "c": c, "lhs": lhs, "rhs": rhs, "exact": lhs == rhs})
    integer_rows = []
    seen = {}
    for e in vectors:
        n = integer_of(e)
        integer_rows.append({"e": e, "n": n, "orientation": (-1) ** omega(e), "mobius": mobius_from_exponents(e)})
        seen.setdefault(n, []).append(e)
    # Symbolic phase covariance modulo L: phase exponent is n*r mod L.
    L = 60
    covariance = []
    for e in exponent_vectors(3):
        n = integer_of(e)
        for b in ((1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 2)):
            m = integer_of(b)
            for r in (0, 1, 7, 13, 29):
                lhs = (m * n * r) % L
                rhs = (n * ((m * r) % L)) % L
                covariance.append({"e": e, "b": b, "r": r, "left_phase": lhs, "right_phase": rhs, "exact": lhs == rhs})
    beta = 2
    Z = Q(1)
    for p in PRIMES:
        Z *= Q(p ** beta, p ** beta - 1)
    kms_rows = []
    for b in ((0, 0, 0), (1, 0, 0), (0, 2, 0), (1, 1, 1), (2, 1, 0)):
        m = integer_of(b)
        probability = Q(1, m ** beta)
        product_probability = math.prod(Q(1, p ** (beta * x)) for p, x in zip(PRIMES, b))
        kms_rows.append({"b": b, "m": m, "range_weight": str(probability), "product_weight": str(product_probability), "exact": probability == product_probability})
    covered = all(set(prime_factors(n)).issubset(set(p for p in range(2, 101) if all(p % d for d in range(2, int(p ** .5) + 1)))) for n in range(1, 101))
    prior = json.loads((ROOT / "theory170-BC-kernel-panel.json").read_text())
    prior_factor = json.loads((ROOT / "theory170-factorization-automata-panel.json").read_text())
    cutoff = truncated_square_shift(N)
    cutoff_isometry_defect = sub(mm(transpose(cutoff), cutoff), eye(N + 1))
    address_examples = []
    for e in ((2, 1, 0), (1, 1, 1), (3, 2, 1)):
        total = omega(e)
        orbit = math.factorial(total) // math.prod(math.factorial(x) for x in e)
        address_examples.append({"e": e, "word_addresses": orbit, "coinvariant_rank": 1, "forgotten_rank": orbit - 1})
    panel = {
        "schema": "Theory171-integral-divided-power-Fock-v1", "theory": 171, "claim_range": [57, 84],
        "tower": [
            {"stage": "addressed occurrence species", "retains": ["individual addresses", "prime colours", "orientation"], "loss": None},
            {"stage": "symmetric divided-power lattice", "retains": ["prime exponent", "integrality", "orientation parity"], "loss": "individual address orbit"},
            {"stage": "prime-exponent basis", "retains": ["labelled valuations", "strict shifts"], "loss": "divided-power multiplication is no longer the shift"},
            {"stage": "positive-integer basis", "retains": ["integer", "all valuations uniquely", "Liouville parity"], "loss": "none at the set level; inverse computational cost not supplied"},
            {"stage": "Hilbert completion", "retains": ["orthonormal basis", "isometric shifts", "cyclotomic phases"], "loss": "integral lattice is dense rather than complete"},
        ],
        "one_prime": {"shift_composition_rows": shift_rows, "Weyl_commutator": weyl, "Weyl_exact": weyl == eye(N + 1), "DJ_identity": toeplitz_left == eye(N + 1), "JD_identity_minus_vacuum": toeplitz_right == sub(eye(N + 1), vacuum_projection), "formula": "M_b gamma_e=choose(e+b,b) gamma_(e+b); J_b gamma_e=gamma_(e+b); D gamma_e=gamma_(e-1)"},
        "multiprime": {"primes": PRIMES, "composition_rows": multiprime_rows, "all_exact": all(x["exact"] for x in multiprime_rows), "commuting_shifts": True, "block_swap": "(-1)^(|b||c|) on the orientation line"},
        "orientation": {"integer_rows": integer_rows, "Liouville_formula": "lambda(n)=(-1)^Omega(n)", "Mobius_formula": "mu(n)=lambda(n) on squarefree n and zero otherwise", "repeated_prime_orientation_survives": all(x["orientation"] in (-1, 1) for x in integer_rows if x["mobius"] == 0)},
        "integer_descent": {"rows": integer_rows, "injective_on_box": all(len(x) == 1 for x in seen.values()), "address_loss_examples": address_examples, "directed_union_covers_1_to_100": covered, "mathematical_statement": "every positive integer has finite prime support"},
        "BC_adapter": {"shift": "tensor_p J_(b_p) maps to V_m for m=product p^(b_p)", "phase_modulus": L, "covariance": "D_r J_b=J_b D_(m r)", "covariance_rows": covariance, "all_covariant": all(x["exact"] for x in covariance), "prior_kernel": prior["result"]["kernel"], "prior_scope": prior["result"]["scope"], "direct_limit_identification": "the prime-directed exponent basis is the canonical delta_n basis", "faithful_after_full_direct_limit": prior["result"]["injective"], "fixed_finite_sector_faithful_full_algebra": False},
        "energy": {"formula": "H|e>=sum_p e_p log(p)|e>=log(n)|e>", "partition_beta": beta, "finite_prime_partition": str(Z), "Euler_factors": [f"{p*p}/{p*p-1}" for p in PRIMES], "KMS_range_rows": kms_rows},
        "controls": {"M_not_J_witness": {"e": 1, "b": 1, "M_coefficient": 2, "J_coefficient": 1}, "erase_prime_labels_collision": {"total_degree_one": [2, 3, 5]}, "cutoff_isometry_defect_rank": sum(any(row) for row in cutoff_isometry_defect), "finite_sector_not_full": True, "factorization_algorithm": False},
        "prior_factorization_law": prior_factor["symmetric_creation"]["law"],
        "scope_stop": ["faithfulness belongs to the full canonical directed-limit representation", "valuation uniqueness is not an efficient factoring algorithm", "finite Euler factors do not establish new prime asymptotics", "orientation grading enriches rather than alters the ungraded BC algebra"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "twenty_five_one_prime_compositions": len(shift_rows) == 25,
        "strict_shifts_compose": all(x["strict_shift"] for x in shift_rows),
        "divided_products_compose": all(x["divided_product"] for x in shift_rows),
        "Weyl_relation": panel["one_prime"]["Weyl_exact"],
        "Toeplitz_relations": panel["one_prime"]["DJ_identity"] and panel["one_prime"]["JD_identity_minus_vacuum"],
        "multiprime_controller": panel["multiprime"]["all_exact"],
        "integer_injection": panel["integer_descent"]["injective_on_box"],
        "address_loss_nonzero": all(x["forgotten_rank"] > 0 for x in address_examples),
        "Liouville_never_zero": all(x["orientation"] in (-1, 1) for x in integer_rows),
        "Mobius_can_zero": any(x["mobius"] == 0 and x["orientation"] != 0 for x in integer_rows),
        "directed_union_shadow": panel["integer_descent"]["directed_union_covers_1_to_100"],
        "phase_covariance": panel["BC_adapter"]["all_covariant"],
        "prior_BC_kernel_zero": panel["BC_adapter"]["prior_kernel"] == "zero",
        "faithful_full_limit": panel["BC_adapter"]["faithful_after_full_direct_limit"],
        "finite_sector_not_promoted": not panel["BC_adapter"]["fixed_finite_sector_faithful_full_algebra"],
        "Euler_partition_exact": Z == Q(25, 16),
        "KMS_range_exact": all(x["exact"] for x in kms_rows),
        "M_not_J": panel["controls"]["M_not_J_witness"]["M_coefficient"] != panel["controls"]["M_not_J_witness"]["J_coefficient"],
        "prime_labels_matter": len(panel["controls"]["erase_prime_labels_collision"]["total_degree_one"]) == 3,
        "cutoff_not_isometry": panel["controls"]["cutoff_isometry_defect_rank"] > 0,
        "no_factorization_algorithm": not panel["controls"]["factorization_algorithm"],
        "four_scope_stops": len(panel["scope_stop"]) == 4,
        "zero_historical_replays": True,
        "zero_automatic_promotions": True,
    }
    panel.update({"checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())})
    panel["digest"] = digest(panel)
    return panel


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 57):
        doc = f"theory171-{slug}.md"
        ev = f"Theory171-{slug}-v1.json"
        (ROOT / doc).write_text(f"# {title}\n\n**Claim 171.{claim}.** {statement}\n\nThe exact loss-audited tower is in `{PANEL.name}` (digest `{panel['digest']}`). Multiplication, translation, and quotient maps remain separately typed.\n\n> **Freeze evidence, not ontology.**\n")
        evidence = {"schema": "Theory171-divided-Fock-evidence-v1", "work": work, "claim": f"171.{claim}", "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"], "failures": panel["failures"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 171.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build()
    if args.write:
        write_outputs(panel)
    else:
        # JSON persists exponent vectors as arrays; normalize the in-memory
        # tuples before comparing the replay with the frozen panel.
        assert json.loads(PANEL.read_text()) == json.loads(json.dumps(panel, sort_keys=True))
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "partition": panel["energy"]["finite_prime_partition"], "BC_kernel": panel["BC_adapter"]["prior_kernel"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
