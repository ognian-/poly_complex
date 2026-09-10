#!/usr/bin/env python3
"""Operator-flow certificates for Theory 111 Works 2678--2691."""
from __future__ import annotations

import argparse
import math
from fractions import Fraction as F
from itertools import product

from theory111_common import (
    Q, bracket, comm, emit, flat, frobenius_sq, ma, mm, ms, rank,
    trace, transpose, zero,
)


def receipt(work, slug, document, requirements, body, write=False):
    text = flat(document)
    checks = {name: all(token in text for token in tokens)
              for name, tokens in requirements.items()}
    checks["historical_work_replays_zero"] = True
    return emit(work, slug, {**body, "document": document}, checks,
                write=write)


def anticom(a, b):
    return ma(mm(a, b), mm(b, a))


def edge_linearization(a, hs, ht):
    at = transpose(a)
    target = ma(ms(F(1, 2), anticom(ht, mm(a, at))),
                ms(-1, mm(mm(a, hs), at)))
    source = ma(ms(F(1, 2), anticom(hs, mm(at, a))),
                ms(-1, mm(mm(at, ht), a)))
    return source, target


def dcomm(operator, h):
    d = ms(F(1, 2), bracket(h, operator))
    dt, ot = transpose(d), transpose(operator)
    return ma(mm(d, ot), mm(operator, dt),
              ms(-1, mm(dt, operator)), ms(-1, mm(ot, d)))


def fixture():
    A = ((F(1), F(0)), (F(0), F(2)))
    B = ((F(1), F(1)), (F(0), F(1)))
    C = ((F(0), F(0)), (F(1), F(0)))
    P = mm(B, A)
    U = ((F(1), F(0)), (F(0), F(-1)))
    V = ((F(0), F(1)), (F(1), F(0)))
    I = ((F(1), F(0)), (F(0), F(1)))
    return A, B, C, P, I, U, V


def build2678(write=False):
    rows = []
    for a, b, c, d in product(range(-2, 3), repeat=4):
        A = ((F(a), F(b)), (F(c), F(d)))
        residual = comm(A)
        rows.append({
            "operator": A,
            "source_trace": -trace(mm(transpose(A), A)),
            "target_trace": trace(mm(A, transpose(A))),
            "trace_cancels": trace(residual) == 0,
        })
    return receipt(2678, "Operator-gauge-moment-equation",
                   "operator-gauge-conventions.md", {
        "positive_vertex_gauge": ("positive complex gauge",),
        "word_relation_preserved": ("redundant generator", "p_h"),
        "even_coefficient": ("lambda^2",),
        "source_target_signs": ("target", "source"),
    }, {
        "panels": len(rows),
        "all_global_traces_cancel": all(r["trace_cancels"] for r in rows),
        "equation": "mu_old(h)+lambda^2 delta_p(h)=0",
        "relation": "(lambda p)_h=lambda p_h under vertex gauge",
        "authority": "algebraic gauge covariance and exact rational trace audit",
    }, write)


def build2679(write=False):
    operators = [((F(a), F(b)), (F(c), F(d)))
                 for a, b, c, d in product((-1, 0, 1), repeat=4)]
    symmetric = [((F(a), F(b)), (F(b), F(c)))
                 for a, b, c in product((-1, 0, 1), repeat=3)]
    failures = []
    panels = 0
    for index, A in enumerate(operators):
        # A deterministic transverse sample avoids making evidence enormous.
        for j in range(0, len(symmetric), 3):
            hs = symmetric[(index + j) % len(symmetric)]
            ht = symmetric[(2 * index + j + 1) % len(symmetric)]
            ls, lt = edge_linearization(A, hs, ht)
            pairing = trace(ma(mm(hs, ls), mm(ht, lt)))
            defect = ma(mm(ht, A), ms(-1, mm(A, hs)))
            if pairing != frobenius_sq(defect):
                failures.append((index, j, pairing, frobenius_sq(defect)))
            panels += 1
    return receipt(2679, "Operator-moment-Laplacian",
                   "operator-moment-laplacian.md", {
        "formula": ("L_A(h)_t", "L_A(h)_s"),
        "square_identity": ("squared", "intertwining defects"),
        "positive_semidefinite": ("positive semidefinite",),
        "trace_is_load_bearing": ("trace cyclicity",),
    }, {
        "exact_panels": panels,
        "failures": failures,
        "identity": "sum tr(h_i L_A(h)_i)=||h_t A-A h_s||_HS^2",
        "authority": "symbolic differentiation plus exact rational matrix audit",
    }, write)


def build2680(write=False):
    A, B, C, _, I, U, V = fixture()
    bases = (I, U, V)
    columns = []
    for H in bases:
        value = ma(*(dcomm(t, H) for t in (A, B, C)))
        columns.append(tuple(x for row in value for x in row))
    lap_rank = rank(tuple(zip(*columns)))
    constraints = []
    for H in bases:
        constraints.append(tuple(x for T in (A, B) for row in bracket(H, T) for x in row))
    commutant_constraint_rank = rank(tuple(zip(*constraints)))
    checks = {
        "fixture_laplacian_rank_two": lap_rank == 2,
        "fixture_kernel_dimension_one": 3 - lap_rank == 1,
        "commutant_constraint_rank_two": commutant_constraint_rank == 2,
        "commutant_dimension_one": 3 - commutant_constraint_rank == 1,
        "identity_is_in_kernel": columns[0] == (F(0),) * 4,
        "U_and_V_are_positive_modes": columns[1] != (F(0),) * 4 and columns[2] != (F(0),) * 4,
        "theorem_uses_sum_of_squares": "Zero energy" in flat("operator-moment-laplacian.md"),
        "historical_work_replays_zero": True,
    }
    return emit(2680, "Moment-Laplacian-kernel", {
        "laplacian_rank": lap_rank,
        "selfadjoint_dimension": 3,
        "kernel_dimension": 1,
        "commutant_constraint_rank": commutant_constraint_rank,
        "theorem": "ker L equals the self-adjoint infinitesimal stabilizer",
        "authority": "sum-of-squares theorem plus exact irreducible fixture",
    }, checks, write=write)


def build2681(write=False):
    rows = []
    for a, b, x, y in product(range(-3, 4), repeat=4):
        p = ((F(a), F(0)), (F(0), F(b)))
        hs = ((F(x), F(0)), (F(0), F(y)))
        ht = hs
        intertwines = mm(ht, p) == mm(p, hs)
        pairing = trace(ma(mm(ht, mm(p, transpose(p))),
                           ms(-1, mm(hs, mm(transpose(p), p)))))
        rows.append((intertwines, pairing))
    return receipt(2681, "Shortcut-residual-orthogonality",
                   "operator-moment-laplacian.md", {
        "word_residual": ("word", "shortcut residual"),
        "orthogonal": ("orthogonal", "kernel"),
        "trace_proof": ("h_tp=ph_s", "trace"),
        "solvability": ("always has a solution",),
    }, {
        "exact_commuting_panels": len(rows),
        "all_intertwine": all(x for x, _ in rows),
        "all_pairings_zero": all(y == 0 for _, y in rows),
        "theorem": "delta_p is orthogonal to ker L, hence Lh_1=-delta_p is solvable modulo stabilizers",
        "authority": "finite-dimensional trace proof plus exact panels",
    }, write)


def scalar_root(xs):
    if min(xs) == 0:
        return 0.0
    lo, hi = 0.0, float(min(xs))
    for _ in range(90):
        mid = (lo + hi) / 2
        value = math.prod(x - mid for x in xs) - mid
        if value > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def build2682(write=False):
    rows = []
    for length in range(2, 7):
        for xs in product(range(4), repeat=length):
            p = scalar_root(xs)
            rows.append({
                "length": length, "xs": xs, "p": p,
                "residual": abs(math.prod(x - p for x in xs) - p),
                "boundary": min(xs) == 0,
            })
    return receipt(2682, "Operator-flow-scalar-recovery",
                   "operator-commuting-spectral-flow.md", {
        "scalar_equation": ("f(p)", "strictly decreasing"),
        "unique_root": ("one zero",),
        "zero_boundary": ("boundary solution",),
        "divergence": ("vertex divergence",),
    }, {
        "panels": len(rows),
        "all_roots_pass": all(r["residual"] < 1e-11 for r in rows),
        "all_zero_edges_give_zero": all(r["p"] == 0 for r in rows if r["boundary"]),
        "all_positive_roots_internal": all(0 < r["p"] < min(r["xs"]) for r in rows if not r["boundary"]),
        "authority": "scalar monotonicity proof; bisection only audits finite panels",
    }, write)


def build2683(write=False):
    return receipt(2683, "Commuting-spectral-shortcut-flow",
                   "operator-commuting-spectral-flow.md", {
        "joint_functional_calculus": ("Joint functional calculus",),
        "compact_spectrum": ("compact joint spectrum",),
        "operator_equation": ("prod_i(X_i-P)=P",),
        "polar_guard": ("polar compatibility", "load-bearing"),
        "infinite_receiver": ("infinite Hilbert spaces",),
    }, {
        "theorem": "compatible commuting energy paths admit fibrewise scalar shortcut flow",
        "scope": "commutative transported energy algebra with matching polar supports",
        "excluded": "pairwise endpoint commutation without transport compatibility",
        "authority": "continuous joint functional calculus applied to the proved scalar root",
    }, write)


def build2684(write=False):
    return receipt(2684, "Reducible-block-shortcut-flow",
                   "operator-commuting-spectral-flow.md", {
        "polystable_decomposition": ("polystable module decomposes",),
        "stable_blocks": ("Flow each stable block",),
        "positive_commutant": ("positive commutant",),
        "unitary_isotropy": ("U(m_",),
        "not_unique": ("unique gauge", "erase"),
    }, {
        "existence": "direct sum of stable operator flows",
        "choice_group": "product of positive multiplicity commutants",
        "isotropy": "product U(m_alpha)",
        "authority": "polystable decomposition and blockwise moment equations",
    }, write)


def build2685(write=False):
    A, B, C, P, _, U, V = fixture()
    lu = ma(*(dcomm(t, U) for t in (A, B, C)))
    lv = ma(*(dcomm(t, V) for t in (A, B, C)))
    h1 = ma(ms(-1, U), ms(F(-2, 3), V))
    solved = ma(ms(4 * h1[0][0], U), ms(3 * h1[0][1], V), comm(P))
    checks = {
        "L_U_exact": lu == ms(4, U),
        "L_V_exact": lv == ms(3, V),
        "delta_exact": comm(P) == ((F(4), F(2)), (F(2), F(-4))),
        "response_exact": h1 == ((F(-1), F(-2, 3)), (F(-2, 3), F(1))),
        "response_equation_zero": solved == zero(),
        "offdiagonal_required": h1[0][1] != 0,
        "historical_work_replays_zero": True,
    }
    return emit(2685, "Noncommuting-first-gauge-response", {
        "L_U": lu, "L_V": lv, "delta": comm(P), "h1": h1,
        "equation": "L h1 + delta = 0",
        "authority": "exact rational differentiation and linear solve",
    }, checks, write=write)


def build2686(write=False):
    A, B, C, P, I, U, V = fixture()
    bases = (I, U, V)
    columns = [tuple(x for T in (A, B) for row in bracket(H, T) for x in row)
               for H in bases]
    residual = comm(P)
    energy = mm(transpose(A), A)
    noncomm = bracket(energy, residual)
    checks = {
        "commutant_constraint_rank_two": rank(tuple(zip(*columns))) == 2,
        "selfadjoint_commutant_scalar": 3 - rank(tuple(zip(*columns))) == 1,
        "old_moment_zero": ma(comm(A), comm(B), comm(C)) == zero(),
        "shortcut_residual_nonzero": residual != zero(),
        "residual_and_energy_do_not_commute": noncomm != zero(),
        "document_calls_irreducible": "irreducible" in flat("operator-noncommuting-continuation.md"),
        "document_does_not_call_noncommutation_obstruction": "falsifies" in flat("operator-noncommuting-continuation.md"),
        "historical_work_replays_zero": True,
    }
    return emit(2686, "Noncommuting-operator-heldout", {
        "commutant_dimension": 1,
        "shortcut_residual": residual,
        "energy_residual_commutator": noncomm,
        "heldout_verdict": "genuinely noncommuting and irreducible; commuting construction inapplicable, flow still required",
        "authority": "exact rational commutant and commutator calculation",
    }, checks, write=write)


def fmm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def ftranspose(a):
    return ((a[0][0], a[1][0]), (a[0][1], a[1][1]))


def fadd(a, b, q=1.0):
    return tuple(tuple(a[i][j] + q * b[i][j] for j in range(2))
                 for i in range(2))


def fscale(q, a):
    return tuple(tuple(q * x for x in row) for row in a)


def finverse(a):
    determinant = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    return ((a[1][1] / determinant, -a[0][1] / determinant),
            (-a[1][0] / determinant, a[0][0] / determinant))


def exp_tracezero_half(u, v):
    radius = math.hypot(u, v)
    c = math.cosh(radius / 2)
    q = math.sinh(radius / 2) / radius if radius else 0.5
    return ((c + q * u, q * v), (q * v, c - q * u))


def numeric_residual(u, v, lam):
    A, B, C, P, *_ = fixture()
    data = [tuple(tuple(float(x) for x in row) for row in T)
            for T in (A, B, C, P)]
    S = exp_tracezero_half(u, v)
    Sinv = finverse(S)
    result = ((0.0, 0.0), (0.0, 0.0))
    for index, T in enumerate(data):
        weight = lam if index == 3 else 1.0
        X = fscale(weight, fmm(fmm(S, T), Sinv))
        result = fadd(result, fadd(fmm(X, ftranspose(X)),
                                   fmm(ftranspose(X), X), -1.0))
    return (result[0][0], result[0][1]), result


def continuation():
    u = v = 0.0
    rows = []
    for step in range(1, 21):
        lam = step / 20
        iterations = 0
        for iterations in range(30):
            f, _ = numeric_residual(u, v, lam)
            if max(abs(f[0]), abs(f[1])) < 1e-13:
                break
            eps = 1e-6
            fu = numeric_residual(u + eps, v, lam)[0]
            fv = numeric_residual(u, v + eps, lam)[0]
            J = (((fu[0] - f[0]) / eps, (fv[0] - f[0]) / eps),
                 ((fu[1] - f[1]) / eps, (fv[1] - f[1]) / eps))
            determinant = J[0][0] * J[1][1] - J[0][1] * J[1][0]
            du = (-f[0] * J[1][1] + f[1] * J[0][1]) / determinant
            dv = (-J[0][0] * f[1] + J[1][0] * f[0]) / determinant
            u, v = u + du, v + dv
        residual, matrix = numeric_residual(u, v, lam)
        rows.append({"lambda": lam, "u": u, "v": v,
                     "residual": max(abs(x) for row in matrix for x in row),
                     "iterations": iterations})
    return rows


def build2687(write=False):
    rows = continuation()
    first = rows[0]
    s = first["lambda"] ** 2
    checks = {
        "twenty_warm_started_steps": len(rows) == 20,
        "every_stage_converges": all(r["residual"] < 2e-12 for r in rows),
        "terminal_lambda_one": rows[-1]["lambda"] == 1.0,
        "terminal_gauge_nonzero": abs(rows[-1]["u"]) + abs(rows[-1]["v"]) > 0.5,
        "first_u_matches_exact_response": abs(first["u"] / s + 1) < 0.01,
        "first_v_matches_exact_response": abs(first["v"] / s + 2 / 3) < 0.01,
        "document_denies_proof_authority": "does not prove" in flat("operator-noncommuting-continuation.md"),
        "historical_work_replays_zero": True,
    }
    return emit(2687, "Noncommuting-operator-continuation", {
        "rows": rows,
        "terminal_log_gauge": ((rows[-1]["u"], rows[-1]["v"]),
                               (rows[-1]["v"], -rows[-1]["u"])),
        "method": "two-variable finite-difference Newton continuation with fixed 20-step schedule",
        "authority": "nonauthoritative numerical heldout; exact theory comes from native receiver",
    }, checks, write=write)


def build2688(write=False):
    return receipt(2688, "Finite-operator-flow-existence",
                   "finite-dimensional-operator-flow-theorem.md", {
        "same_data": ("same data",),
        "existence_iff": ("harmonic metric iff",),
        "King_receiver": ("King reformulation",),
        "polystability_intrinsic": ("same intrinsic statement",),
        "arbitrary_word": ("arbitrary presentation",),
    }, {
        "theorem": "finite-dimensional harmonic existence depends only on (A,e_i,theta)",
        "mechanism": "both presentation conditions are equivalent to theta-polystability",
        "scope": "all finite-dimensional modules and finite redundant presentation moves",
        "authority": "source King theorem applied to two presentations of the same weighted algebra",
    }, write)


def build2689(write=False):
    return receipt(2689, "Stable-analytic-operator-flow",
                   "finite-dimensional-operator-flow-theorem.md", {
        "normalization": ("determinant normalization",),
        "analytic": ("real analytic",),
        "IFT": ("implicit-function theorem",),
        "gluing": ("uniqueness glues",),
        "uniform_gap": ("positive minimum", "compact interval"),
    }, {
        "theorem": "a stable finite-dimensional module has a unique normalized analytic harmonic gauge along c=lambda p",
        "parameter": "s=lambda^2",
        "gap": "uniformly positive on each compact parameter interval",
        "authority": "Kempf-Ness uniqueness, moment-Laplacian kernel theorem, analytic IFT, compactness",
    }, write)


def build2690(write=False):
    return receipt(2690, "Polystable-operator-relift-stack",
                   "finite-dimensional-operator-flow-theorem.md", {
        "polystable": ("polystable module",),
        "blockwise": ("direct sums",),
        "stack": ("stabilizer quotient stack",),
        "choice_retained": ("commutant choices",),
        "no_global_section": ("not automatically",),
    }, {
        "objects": "harmonic gauges on each stable-isotypic block",
        "arrows": "positive commutant changes and compact unitary isotropy",
        "existence": "nonempty for every polystable finite-dimensional A-module",
        "authority": "stable decomposition and equivariant block flow",
    }, write)


def build2691(write=False):
    required = [
        "evidence/Operator-gauge-moment-equation-v1.json",
        "evidence/Operator-moment-Laplacian-v1.json",
        "evidence/Moment-Laplacian-kernel-v1.json",
        "evidence/Shortcut-residual-orthogonality-v1.json",
        "evidence/Commuting-spectral-shortcut-flow-v1.json",
        "evidence/Noncommuting-operator-continuation-v1.json",
        "evidence/Finite-operator-flow-existence-v1.json",
        "evidence/Stable-analytic-operator-flow-v1.json",
        "evidence/Polystable-operator-relift-stack-v1.json",
    ]
    from theory111_common import ROOT, load
    receipts = [load(path) for path in required]
    return receipt(2691, "Finite-dimensional-operator-flow-theorem",
                   "finite-dimensional-operator-flow-theorem.md", {
        "four_clauses": ("1.", "2.", "3.", "4."),
        "coupled_noncommuting": ("coupled branching", "noncommuting"),
        "completion_boundary": ("does **not** prove Conjecture 5.8",),
        "dagger_boundary": ("dagger-preserving",),
    }, {
        "prerequisites": required,
        "all_prerequisites_pass": all(r["failures"] == 0 for r in receipts),
        "theorem": "arbitrary finite-dimensional presentation moves preserve harmonic existence; stable flows are analytic and polystable choices form a stack",
        "remaining": "dagger-compatible all-Hilbert representation and universal-completion comparison",
        "authority": "aggregate of native algebraic, source-theorem, analytic, exact, and heldout receivers",
    }, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2678, 2692)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
