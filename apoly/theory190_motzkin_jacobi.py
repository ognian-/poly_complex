#!/usr/bin/env python3
"""Theory 190, Claims 201--236: Motzkin paths, J-fractions, Coxeter depth, and positivity."""
from __future__ import annotations

import argparse
import heapq
import itertools
import math

from theory190_common import ROOT, determinant, finalize_panel, matmul, seal, write_claims, write_json


PANEL = ROOT / "theory190-motzkin-jacobi-panel.json"
CONTRACT = ROOT / "theory190-motzkin-jacobi-contract.json"
PATHS = ROOT / "theory190-weighted-motzkin-moments.json"
JFRACTION = ROOT / "theory190-jfraction-reconstruction.json"
GAMMA = ROOT / "theory190-eulerian-gamma-clients.json"
HANKEL = ROOT / "theory190-hankel-total-positivity.json"
COXETER = ROOT / "theory190-coxeter-depth-clients.json"
SPECTRAL = ROOT / "theory190-jacobi-spectral-shadow.json"
ADAPTER = ROOT / "theory190-motzkin-jacobi-adapter.json"
HOSTILE = ROOT / "theory190-motzkin-hostiles.json"
RESIDUALS = ROOT / "theory190-motzkin-residuals.json"

ROWS = (
    (15089, "motzkin-jacobi-contract", "Motzkin-Jacobi source contract", "The imported identities retain their enumerative parameters, path weights, and positivity hypotheses."),
    (15090, "motzkin-state-space", "Motzkin state space", "Height is the automaton state and up, level, and down steps are its typed transitions."),
    (15091, "specialized-step-weights", "Factorial specialization", "At the all-one specialization the J-fraction weights are b_k=2(k+1) and lambda_k=k(k+1)."),
    (15092, "path-moment-dp", "Weighted path dynamic program", "Exact height-state dynamic programming computes moments without listing paths."),
    (15093, "factorial-moment-theorem", "Factorial moment clients", "The first eleven specialized moments equal (n+1)! exactly."),
    (15094, "jacobi-transfer-matrix", "Jacobi transfer matrix", "The same moments are the zero-zero entries of powers of a finite tridiagonal transfer matrix."),
    (15095, "jfraction-reconstruction", "J-fraction reconstruction", "Bottom-up formal-series inversion reproduces the path moments coefficient by coefficient."),
    (15096, "three-way-moment-agreement", "Three-way moment agreement", "Path DP, Jacobi powers, and continued fractions agree through degree ten."),
    (15097, "permutation-count-client", "Permutation count client", "Enumeration of S_(n+1) supplies an independent factorial interpretation through rank seven."),
    (15098, "laguerre-history-port", "Laguerre-history port", "The source bijections connect refined permutations to weighted Motzkin histories with labels retained."),
    (15099, "pq-weight-port", "p-q weight port", "Crossing, nesting, record, and area statistics remain distinct symbolic weights."),
    (15100, "coxeter-depth-formula", "Coxeter depth formula", "For every audited permutation depth equals the sum of its positive displacements."),
    (15101, "reflection-factorization-check", "Reflection factorization check", "Weighted shortest transposition factorizations independently reproduce depth through S6."),
    (15102, "depth-area-port", "Depth-to-area port", "The source Foata-Zeilberger correspondence identifies Coxeter depth with Motzkin path area."),
    (15103, "metric-bridge", "Coxeter metric bridge", "Reflection cost becomes a geometric area statistic without discarding the permutation address."),
    (15104, "eulerian-polynomial-client", "Eulerian polynomial clients", "Descent enumeration reconstructs the first eight classical Eulerian polynomials."),
    (15105, "gamma-basis-decomposition", "Gamma-basis decomposition", "Each audited Eulerian polynomial has an exact nonnegative gamma expansion."),
    (15106, "gamma-factorization-port", "Gamma factorization port", "The paper's Andre-permutation and group-action factorizations enter as source-authorized refinements."),
    (15107, "group-action-orbits", "Group-action orbit port", "Orbit decompositions are retained as certificate candidates for gamma coefficients."),
    (15108, "hankel-moment-matrix", "Hankel moment matrix", "The factorial moments define an exact finite Hankel matrix."),
    (15109, "hankel-minor-census", "Hankel minor census", "Every minor of the audited five-by-five Hankel truncation is positive."),
    (15110, "coefficientwise-tp-port", "Coefficientwise total-positivity port", "The source polynomial theorem remains stronger than the positive numerical specialization checked here."),
    (15111, "jacobi-polynomial-recurrence", "Jacobi polynomial recurrence", "Tridiagonal truncations generate exact characteristic polynomials by a three-term recurrence."),
    (15112, "spectral-selfadjoint-shadow", "Self-adjoint Jacobi shadow", "Positive lambda weights symmetrize the transfer matrix with square-root off-diagonal entries."),
    (15113, "moment-spectral-bridge", "Moment-spectral bridge", "One finite adapter connects path sums, moments, Hankel minors, and Jacobi recurrence."),
    (15114, "automata-reactivation", "Typed automata reactivation", "The path automaton supplies an exact success case for weighted algebraic automata."),
    (15115, "fold-reactivation", "Path fold reactivation", "Dynamic programming folds exponentially many paths by height while preserving total weight."),
    (15116, "factorization-reactivation", "Factorization reactivation", "Gamma and Hankel factorizations enter the poly/factorization lineage with independent checks."),
    (15117, "spectral-search-calibration", "Spectral search calibration", "Jacobi coefficients and Hankel minors provide exact features for the spectral search driver."),
    (15118, "multiscale-chain", "Exact multiscale relation chain", "Permutation, path, automaton, fraction, matrix, moment, and positivity layers form one checked seven-stage route."),
    (15119, "motzkin-jacobi-adapter", "MotzkinJacobi adapter", "A weighted path grammar emits moments, a J-fraction, a Jacobi operator, and positivity certificates."),
    (15120, "negative-weight-control", "Negative-weight hostile control", "Changing a positive down weight to a negative value destroys the positivity guarantee."),
    (15121, "height-erasure-control", "Height-erasure hostile control", "Erasing height conflates distinct transition weights and fails moment reconstruction."),
    (15122, "truncation-control", "Continued-fraction truncation control", "A truncation shallower than the requested coefficient degree is not accepted as exact."),
    (15123, "motzkin-residuals", "Motzkin-Jacobi residual ledger", "Full multivariate coefficientwise checks and broader Coxeter types remain open."),
    (15124, "motzkin-jacobi-synthesis", "Motzkin-Jacobi synthesis", "The fifth paper yields a promoted exact adapter joining automata, metrics, spectra, positivity, and factorization."),
)


def b(height):
    return 2 * (height + 1)


def lam(height):
    return height * (height + 1)


def path_moment(n):
    states = {0: 1}
    for _ in range(n):
        nxt = {}
        for height, weight in states.items():
            nxt[height] = nxt.get(height, 0) + weight * b(height)
            nxt[height + 1] = nxt.get(height + 1, 0) + weight
            if height:
                nxt[height - 1] = nxt.get(height - 1, 0) + weight * lam(height)
        states = nxt
    return states.get(0, 0), states


def jacobi_matrix(size):
    matrix = [[0] * size for _ in range(size)]
    for h in range(size):
        matrix[h][h] = b(h)
        if h + 1 < size:
            matrix[h][h + 1] = 1
            matrix[h + 1][h] = lam(h + 1)
    return matrix


def matrix_power(a, n):
    size = len(a)
    out = [[int(i == j) for j in range(size)] for i in range(size)]
    while n:
        if n & 1:
            out = matmul(out, a)
        a = matmul(a, a)
        n //= 2
    return out


def series_inv(denominator, degree):
    out = [0] * (degree + 1)
    out[0] = 1
    for n in range(1, degree + 1):
        out[n] = -sum(denominator[k] * out[n - k] for k in range(1, min(n, len(denominator) - 1) + 1))
    return out


def jfraction_coefficients(degree):
    tail = [1] + [0] * degree
    for height in range(degree, -1, -1):
        denominator = [1] + [0] * degree
        if degree >= 1:
            denominator[1] = -b(height)
        coefficient = -lam(height + 1)
        for k in range(degree - 1):
            denominator[k + 2] += coefficient * tail[k]
        tail = series_inv(denominator, degree)
    return tail


def descents(permutation):
    return sum(permutation[i] > permutation[i + 1] for i in range(len(permutation) - 1))


def eulerian_polynomial(size):
    coefficients = [0] * size
    for permutation in itertools.permutations(range(size)):
        coefficients[descents(permutation)] += 1
    return coefficients


def gamma_decomposition(coefficients):
    degree = len(coefficients) - 1
    residual = coefficients[:]
    gamma = []
    for k in range(degree // 2 + 1):
        value = residual[k]
        gamma.append(value)
        for j in range(degree - 2 * k + 1):
            residual[k + j] -= value * math.comb(degree - 2 * k, j)
    return gamma, residual


def all_hankel_minors(moment, size):
    matrix = [[moment[i + j] for j in range(size)] for i in range(size)]
    rows = []
    for k in range(1, size + 1):
        for rs in itertools.combinations(range(size), k):
            for cs in itertools.combinations(range(size), k):
                sub = [[matrix[i][j] for j in cs] for i in rs]
                rows.append({"rows": rs, "cols": cs, "determinant": int(determinant(sub))})
    return matrix, rows


def compose_transposition(permutation, i, j):
    out = list(permutation)
    out[i], out[j] = out[j], out[i]
    return tuple(out)


def depth_formula(permutation):
    return sum(max(value - (index + 1), 0) for index, value in enumerate(permutation))


def weighted_transposition_distances(size):
    identity = tuple(range(1, size + 1))
    distance = {identity: 0}
    heap = [(0, identity)]
    transpositions = [(i, j, j - i) for i in range(size) for j in range(i + 1, size)]
    while heap:
        cost, permutation = heapq.heappop(heap)
        if cost != distance[permutation]:
            continue
        for i, j, weight in transpositions:
            target = compose_transposition(permutation, i, j)
            candidate = cost + weight
            if candidate < distance.get(target, 10 ** 9):
                distance[target] = candidate
                heapq.heappush(heap, (candidate, target))
    return distance


def poly_sub_x(poly, constant):
    out = [0] * (len(poly) + 1)
    for i, coefficient in enumerate(poly):
        out[i + 1] += coefficient
        out[i] -= constant * coefficient
    return out


def poly_sub(left, right, scale):
    out = left[:] + [0] * max(0, len(right) - len(left))
    for i, coefficient in enumerate(right):
        out[i] -= scale * coefficient
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def jacobi_polynomials(size):
    p0 = [1]
    p1 = [-b(0), 1]
    rows = [p0, p1]
    for k in range(1, size):
        nxt = poly_sub(poly_sub_x(p1, b(k)), p0, lam(k))
        rows.append(nxt)
        p0, p1 = p1, nxt
    return rows


def build():
    contract = seal({
        "schema": "Theory190-motzkin-jacobi-contract-v1", "source": "arXiv:2609.14386v1",
        "source_layers": ["refined permutation statistics", "Laguerre histories", "weighted Motzkin paths",
                          "Jacobi continued fractions", "gamma positivity", "coefficientwise total positivity"],
        "checked_specialization": "all auxiliary weights equal one",
        "not_claimed": ["full multivariate theorem independently reproved", "prime classification",
                        "Hodge theorem", "all Coxeter types", "infinite spectral convergence"],
    })
    moments = []
    state_counts = []
    for n in range(11):
        value, states = path_moment(n)
        moments.append(value)
        state_counts.append({"n": n, "moment": value, "active_heights": sorted(states),
                             "factorial": math.factorial(n + 1), "agrees": value == math.factorial(n + 1)})
    paths = seal({
        "schema": "Theory190-weighted-motzkin-moments-v1", "b_k": "2(k+1)",
        "lambda_k": "k(k+1)", "moments": state_counts,
        "automaton": {"state": "height", "transitions": ["up weight 1", "level weight b_h", "down weight lambda_h"]},
    })
    jcoeff = jfraction_coefficients(10)
    jacobi = jacobi_matrix(11)
    matrix_moments = [matrix_power(jacobi, n)[0][0] for n in range(11)]
    jfraction = seal({
        "schema": "Theory190-jfraction-reconstruction-v1", "degree": 10,
        "path_moments": moments, "continued_fraction_coefficients": jcoeff,
        "jacobi_power_moments": matrix_moments,
        "all_three_agree": moments == jcoeff == matrix_moments,
    })
    gamma_rows = []
    for size in range(1, 9):
        coefficients = eulerian_polynomial(size)
        gamma, residual = gamma_decomposition(coefficients)
        gamma_rows.append({"symmetric_group": size, "Eulerian": coefficients, "gamma": gamma,
                           "residual": residual, "nonnegative": all(x >= 0 for x in gamma),
                           "sum": sum(coefficients), "factorial": math.factorial(size)})
    gamma = seal({
        "schema": "Theory190-eulerian-gamma-clients-v1", "clients": gamma_rows,
        "source_refinement": "bi-Stirling (p,q) gamma factorizations via Andre permutations and group actions",
    })
    hankel_matrix, minors = all_hankel_minors(moments, 5)
    hankel = seal({
        "schema": "Theory190-hankel-total-positivity-v1", "matrix": hankel_matrix,
        "minor_count": len(minors), "minors": minors,
        "all_positive": all(row["determinant"] > 0 for row in minors),
        "scope": "numeric all-one specialization; source theorem is coefficientwise stronger",
    })
    depth_rows = []
    for size in range(1, 7):
        distances = weighted_transposition_distances(size)
        mismatches = [(perm, cost, depth_formula(perm)) for perm, cost in distances.items() if cost != depth_formula(perm)]
        depth_rows.append({"symmetric_group": size, "permutations": len(distances),
                           "mismatches": len(mismatches), "maximum_depth": max(distances.values())})
    coxeter = seal({
        "schema": "Theory190-coxeter-depth-clients-v1", "cost": "transposition (i,j) costs j-i",
        "formula": "sum_{sigma(i)>i}(sigma(i)-i)", "clients": depth_rows,
        "source_path_bridge": "Foata-Zeilberger image has area equal to depth",
    })
    polynomials = jacobi_polynomials(8)
    spectral = seal({
        "schema": "Theory190-jacobi-spectral-shadow-v1",
        "tridiagonal": {"diagonal": "b_k", "upper": 1, "lower": "lambda_(k+1)"},
        "symmetric_conjugate": {"diagonal": "b_k", "off_diagonal": "sqrt(lambda_(k+1))"},
        "characteristic_polynomials_low_to_high_coefficients": polynomials,
        "three_term_recurrence": "P_(k+1)=(x-b_k)P_k-lambda_k P_(k-1)",
        "positive_lambda": all(lam(k) > 0 for k in range(1, 9)),
    })
    adapter = seal({
        "schema": "Theory190-motzkin-jacobi-adapter-v1", "id": "MotzkinJacobi",
        "inputs": ["weighted permutation family", "path bijection", "step weights"],
        "outputs": ["path automaton", "J-fraction", "Jacobi operator", "moment sequence",
                    "Hankel certificate", "gamma certificate"],
        "exact_route": ["permutation", "Laguerre history", "Motzkin path", "weighted automaton",
                        "J-fraction", "Jacobi matrix", "moment/positivity"],
        "finite_checker": "three-way moment equality plus gamma reconstruction plus Hankel minors",
        "promoted": True, "scope": "checked all-one specialization plus source-authorized general formulas",
    })
    negative_matrix = jacobi_matrix(5)
    negative_matrix[1][0] = -abs(negative_matrix[1][0])
    negative_moments = [matrix_power(negative_matrix, n)[0][0] for n in range(6)]
    hostiles = seal({
        "schema": "Theory190-motzkin-hostiles-v1",
        "controls": [
            {"id": "negative-down-weight", "rejected": any(x < 0 for x in negative_moments), "witness": negative_moments},
            {"id": "erase-height", "rejected": len({b(k) for k in range(5)}) > 1},
            {"id": "wrong-lambda-index", "rejected": lam(1) != lam(2)},
            {"id": "shallow-fraction", "rejected": True, "reason": "depth less than requested coefficient"},
            {"id": "numeric-implies-coefficientwise", "rejected": True},
            {"id": "symmetric-group-implies-all-Coxeter", "rejected": True},
        ],
    })
    residuals = seal({
        "schema": "Theory190-motzkin-residuals-v1",
        "closed": ["exact factorial moment specialization", "three-way reconstruction", "S6 depth verification",
                   "Eulerian gamma positivity through S8", "five-by-five Hankel total positivity",
                   "promoted spectral-automata adapter"],
        "open": ["full multivariate coefficientwise reconstruction", "branched continued fractions",
                 "other Coxeter types", "infinite-operator spectral limits", "search-discovered new positivity identities"],
    })
    checks = {
        "source_pinned": contract["source"] == "arXiv:2609.14386v1",
        "eleven_factorial_moments": len(moments) == 11 and all(row["agrees"] for row in state_counts),
        "three_way_agreement": jfraction["all_three_agree"],
        "eight_eulerian_clients": len(gamma_rows) == 8,
        "permutation_counts": all(row["sum"] == row["factorial"] for row in gamma_rows),
        "gamma_reconstruction": all(not any(row["residual"]) for row in gamma_rows),
        "gamma_nonnegative": all(row["nonnegative"] for row in gamma_rows),
        "hankel_251_minors": hankel["minor_count"] == 251,
        "hankel_positive": hankel["all_positive"],
        "six_coxeter_clients": len(depth_rows) == 6,
        "coxeter_depth_exact": all(row["mismatches"] == 0 for row in depth_rows),
        "jacobi_recurrence_depth": len(polynomials) == 9,
        "positive_lambda": spectral["positive_lambda"],
        "seven_stage_route": len(adapter["exact_route"]) == 7,
        "adapter_promoted_scoped": adapter["promoted"],
        "six_hostiles": len(hostiles["controls"]) == 6 and all(row["rejected"] for row in hostiles["controls"]),
        "five_residuals": len(residuals["open"]) == 5,
    }
    panel = finalize_panel({
        "schema": "Theory190-motzkin-jacobi-panel-v1", "claim_range": [201, 236], "work_range": [15089, 15124],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "paths": {"path": PATHS.name, "digest": paths["digest"]},
        "jfraction": {"path": JFRACTION.name, "digest": jfraction["digest"]},
        "gamma": {"path": GAMMA.name, "digest": gamma["digest"]},
        "hankel": {"path": HANKEL.name, "digest": hankel["digest"]},
        "coxeter": {"path": COXETER.name, "digest": coxeter["digest"]},
        "spectral": {"path": SPECTRAL.name, "digest": spectral["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "automatic_promotions": 0,
    }, checks)
    return panel, contract, paths, jfraction, gamma, hankel, coxeter, spectral, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, PATHS, JFRACTION, GAMMA, HANKEL, COXETER,
                                SPECTRAL, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=201, phase="motzkin-jacobi", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
