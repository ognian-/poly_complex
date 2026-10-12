"""Rational KKT certificates for degree-zero positive retained chain sections.

Numerical optimization proposes an active face only. Exact primal feasibility,
stationarity and nonnegative duals decide whether an answer is certified.
"""
import argparse
import json
import sys
from pathlib import Path
from itertools import combinations
from sage.all import QQ, matrix, vector

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'campaign-code/theory389/root'))
from chain_composition_service_v1 import execute as unconstrained
from chain_composition_service_v1 import array, encode, need, no_duplicates


def execute(z):
    need(type(z) is dict and z.get('schema') == 'PositiveChainSectionInput-v1',
         'PositiveChainSectionInput-v1 required')
    old = dict(z, schema='ChainCompositionCorrectionInput-v1')
    raw = unconstrained(old)
    degrees, small = z['degrees'], z['small_degrees']
    n, m = len(degrees), len(small)
    p = array(z['projection'], m, n)
    T = array(z['feasible_section'], n, m)
    G = array(z['metric'], n, n)
    Qi = matrix(QQ, raw['quotient_metric']).inverse()
    W = matrix(QQ, raw['kernel_basis'])
    variables = raw['graded_variables']
    r = raw['tangent_dimension']
    N = matrix(QQ, raw['homogeneous_coordinate_basis'])
    Es = []
    for a, j in variables:
        E = matrix(QQ, n, m)
        E.set_column(j, W.column(a))
        Es.append(E)
    Zs = [sum((c * E for c, E in zip(col, Es)), matrix(QQ, n, m))
          for col in N.columns()]
    H = matrix(QQ, raw['tangent_gram'])
    b = vector(QQ, raw['tangent_pairings'])
    ix = [(i, j) for i in range(n) for j in range(m)
          if degrees[i] == small[j] == 0]
    need(ix, 'nonempty actual degree-zero law block')
    # p0 is a probability pushforward. Higher chain degrees are signed.
    p0 = p.matrix_from_rows_and_columns(
        [i for i, d in enumerate(small) if d == 0],
        [i for i, d in enumerate(degrees) if d == 0])
    need(all(a >= 0 for a in p0.list()) and
         all(sum(c) == 1 for c in p0.columns()),
         'degree-zero projection must be nonnegative column-stochastic')
    A = matrix(QQ, len(ix), r, lambda i, j: Zs[j][ix[i]])
    t = vector(QQ, [T[i, j] for i, j in ix])
    inner = lambda U, V: (Qi * U.transpose() * G * V).trace()
    xfree = -H.solve_right(b) if r else vector(QQ, [])
    if r == 0 and any(a < 0 for a in t):
        bad = next(i for i, a in enumerate(t) if a < 0)
        return dict(schema='PositiveChainSectionResult-v1', status='infeasible-certified',
                    automatic_promotions=0, infeasibility_proved=True,
                    reason='The complete homogeneous chain-section tangent is zero and its unique affine section has a negative law entry.',
                    tangent_dimension=0, negative_entry=list(ix[bad]),
                    negative_value=str(t[bad]), native_composable=False)
    proposed = []
    if all(a >= 0 for a in t + A * xfree):
        proposed.append(())
    else:
        # Local finite budgets are part of the checker contract.
        need(r <= 256 and len(ix) <= 512, 'positive section finite budget')
        import numpy as np
        from scipy.optimize import minimize, LinearConstraint
        af = np.asarray(A, dtype=float).reshape((len(ix), r))
        tf = np.asarray(t, dtype=float)
        hf, bf = np.asarray(H, dtype=float), np.asarray(b, dtype=float)
        result = minimize(lambda x: float(x @ hf @ x / 2 + bf @ x),
                          np.asarray(xfree, dtype=float),
                          jac=lambda x: hf @ x + bf,
                          constraints=[LinearConstraint(af, -tf, np.inf)],
                          method='SLSQP', options={'maxiter': 1500, 'ftol': 1e-12})
        slack = tf + af @ result.x
        near = tuple(i for i, a in enumerate(slack) if abs(a) < 1e-7)
        proposed.append(near)
        # Enumerate only small active portfolios, never silently omit a guard.
        if len(near) <= 12:
            proposed.extend(s for size in range(min(r, len(near)) + 1)
                            for s in combinations(near, size))
    certificate = None
    for face in proposed:
        # Coincident zero entries produce redundant active inequalities. Keep
        # an independent basis for the primal solve, but all active rows for
        # the conic dual certificate below.
        allface = face
        Aa = A.matrix_from_rows(list(face))
        pivots = Aa.transpose().pivots()
        face = tuple(face[i] for i in pivots)
        Aa = A.matrix_from_rows(list(face))
        K = matrix.block([[H, -Aa.transpose()],
                          [Aa, matrix(QQ, len(face), len(face))]])
        rhs = vector(QQ, list(-b) + [-t[i] for i in face])
        sol = K.solve_right(rhs) if K.nrows() else vector(QQ, [])
        x, dual = vector(QQ, sol[:r]), vector(QQ, sol[r:])
        slack = t + A * x
        if all(v >= 0 for v in slack) and not all(v >= 0 for v in dual):
            from sage.all import MixedIntegerLinearProgram
            active = tuple(i for i, v in enumerate(slack) if v == 0)
            P = MixedIntegerLinearProgram(maximization=False, solver='PPL')
            lam = P.new_variable(nonnegative=True)
            grad = H * x + b
            P.set_objective(None)
            for j in range(r):
                P.add_constraint(sum(A[i, j] * lam[k] for k, i in enumerate(active)) == grad[j])
            try:
                P.solve()
                values = P.get_values(lam)
            except Exception:
                continue
            face = active
            dual = vector(QQ, [values.get(k, 0) for k in range(len(face))])
            Aa = A.matrix_from_rows(list(face))
        if all(v >= 0 for v in slack) and all(v >= 0 for v in dual):
            need(H * x + b == Aa.transpose() * dual, 'exact stationarity')
            need(all(slack[i] == 0 for i in face), 'exact complementarity')
            certificate = x, dual, face, slack
            break
    if certificate is None:
        return dict(schema='PositiveChainSectionResult-v1', status='inconclusive',
                    reason='No exact nonnegative-dual active-face certificate within numerical proposal budget.',
                    automatic_promotions=0, infeasibility_proved=False)
    x, dual, face, slack = certificate
    S = T + sum((c * Z for c, Z in zip(x, Zs)), matrix(QQ, n, m))
    D, d = array(z['boundary'], n, n), array(z['small_boundary'], m, m)
    need(p * S == matrix.identity(QQ, m) and D * S == S * d,
         'exact retained chain section')
    S0 = S.matrix_from_rows_and_columns(
        [i for i, q in enumerate(degrees) if q == 0],
        [i for i, q in enumerate(small) if q == 0])
    need(all(v >= 0 for v in S0.list()) and all(sum(c) == 1 for c in S0.columns()),
         'positive normalized degree-zero output')
    return dict(schema='PositiveChainSectionResult-v1', status='checked',
                automatic_promotions=0, optimal_section=encode(S),
                optimal_energy=str(inner(S, S)),
                unconstrained_energy=raw['optimal_energy'],
                positivity_energy_penalty=str(inner(S, S) - QQ(raw['optimal_energy'])),
                tangent_dimension=r, active_indices=[list(ix[i]) for i in face],
                active_duals=list(map(str, dual)), coordinates=list(map(str, x)),
                full_slacks=list(map(str, slack)),
                degree_zero_positive_and_mass_preserving=True,
                exact_KKT_certificate=True, native_composable=False,
                guards=['Only degree-zero entries are probability laws; higher degrees remain signed.',
                        'Exact rational KKT is the optimality certificate; numerical solver is proposal only.',
                        'Strictly positive quadratic metric gives a unique real feasible minimum.',
                        'No automatic integral, equivariant, original-generator or geometric realization.'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    args = parser.parse_args()
    try:
        out = execute(json.loads(Path(args.input).read_text(), object_pairs_hook=no_duplicates))
    except (ValueError, TypeError, KeyError, ZeroDivisionError) as exc:
        out = dict(status='guard-rejected', reason=str(exc), automatic_promotions=0)
    print(json.dumps(out, sort_keys=True))
    raise SystemExit(0 if out['status'] in ('checked', 'inconclusive', 'infeasible-certified') else 2)


if __name__ == '__main__':
    main()
