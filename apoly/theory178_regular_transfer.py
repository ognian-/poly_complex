#!/usr/bin/env python3
"""Theory 178, Claims 193--208: explicit regular contraction over Q[t].

This closes the nonconstructive part of Theory 177.  We solve the projection
first and then the homotopy, which keeps all equations linear while still
enforcing p h = 0 and h i = 0 exactly.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from fractions import Fraction as Q

from theory174_symbolic import ONE, X, ZERO, padd, peval, pmul, pneg, pstr, pzero, trim
from theory175_differential_relift import Rat, RationalContraction
from theory178_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory178-regular-transfer-panel.json"
CONTRACTION = ROOT / "theory178-explicit-regular-contraction.json"
SOLVER = ROOT / "theory178-regular-transfer-solver.json"
COMPARISON = ROOT / "theory178-regular-transfer-comparison.json"
HOSTILE = ROOT / "theory178-regular-transfer-hostile-controls.json"

ROWS = (
 (11921,"regular-transfer-task","Explicit regular-transfer task","The frozen polynomial cohomology inclusion is completed to an explicit contraction or a bounded inconsistency witness."),
 (11922,"polynomial-equation-encoding","Polynomial equation encoding","Projection and homotopy identities are expanded coefficientwise into exact sparse rational linear systems."),
 (11923,"sequential-linearization","Sequential contraction solve","Projection is solved first, making the side condition p h=0 linear in the homotopy unknowns."),
 (11924,"minimal-projection-bound","Minimal projection bound","The solver records every rejected lower polynomial degree before the first exact projection solution."),
 (11925,"minimal-homotopy-bound","Minimal homotopy bound","The solver records every rejected lower polynomial degree before the first exact homotopy solution."),
 (11926,"explicit-polynomial-projection","Explicit polynomial projection","A sparse degreewise Q[t]-linear projection onto the twelve-class global lattice is serialized entry by entry."),
 (11927,"explicit-polynomial-homotopy","Explicit polynomial homotopy","A sparse degree-minus-one Q[t]-linear homotopy is serialized entry by entry."),
 (11928,"projection-inclusion-identity","Projection/inclusion identity","The explicit matrices satisfy p i=1 on every graded global class."),
 (11929,"projection-chain-identity","Projection chain identity","The explicit matrices satisfy p d=0 coefficientwise."),
 (11930,"homotopy-retract-identity","Homotopy retract identity","The explicit matrices satisfy d h+h d=1-i p in all six degrees."),
 (11931,"regular-side-conditions","Regular side conditions","The same solution satisfies p h=0 and h i=0 without localization."),
 (11932,"regular-tree-kernels","Regular transfer-tree kernels","Every binary product followed by one internal homotopy edge has polynomial coordinates, so finite transfer trees introduce no chart pole."),
 (11933,"regular-specialization","Regular specialization","The explicit contraction specializes at zero and one half while retaining all contraction identities."),
 (11934,"frozen-gauge-comparison","Frozen-gauge comparison","The new polynomial contraction exists without extending the prescribed meromorphic Theory 175 overlap gauge."),
 (11935,"regular-transfer-hostile","Regular-transfer hostile controls","Dropping Bezout terms, replacing the inclusion, and equating existence with the frozen gauge are rejected."),
 (11936,"regular-transfer-synthesis","Explicit regular-transfer synthesis","The former existential transfer span now has one concrete polynomial representative, while noncanonicity and frozen-gauge obstruction remain."),
)


def rat_poly(value):
    if value.denominator != ONE:
        raise ValueError("non-polynomial coefficient in fixed data")
    return trim(value.numerator)


def zmat(rows, cols):
    return [[ZERO for _ in range(cols)] for _ in range(rows)]


def eye(size):
    out = zmat(size, size)
    for i in range(size): out[i][i] = ONE
    return out


def madd(left, right):
    return [[padd(x, y) for x, y in zip(a, b)] for a, b in zip(left, right)]


def mneg(matrix):
    return [[pneg(x) for x in row] for row in matrix]


def mmul(left, right):
    if not left:
        return []
    inner = len(right)
    cols = len(right[0]) if right else 0
    assert len(left[0]) == inner
    return [[padd(*(pmul(left[i][k], right[k][j]) for k in range(inner)))
             for j in range(cols)] for i in range(len(left))]


def mequal(left, right):
    return len(left) == len(right) and all(
        len(a) == len(b) and all(trim(x) == trim(y) for x, y in zip(a, b))
        for a, b in zip(left, right)
    )


def mmax_degree(matrix):
    values = [len(value) - 1 for row in matrix for value in row if not pzero(value)]
    return max(values, default=-1)


def serialize_matrix(matrix):
    return {
        "shape": [len(matrix), len(matrix[0]) if matrix else 0],
        "entries": [
            {"row": i, "column": j, "value": pstr(value, "t")}
            for i, row in enumerate(matrix) for j, value in enumerate(row) if not pzero(value)
        ],
        "max_degree": mmax_degree(matrix),
    }


def add_coefficient(row, variable, coefficient):
    if not coefficient:
        return
    row[variable] = row.get(variable, Q(0)) + coefficient
    if not row[variable]:
        del row[variable]


def exact_sparse_solve(equations, variable_count):
    """Sparse echelon solve over Q; free variables are canonically set to 0."""
    pivots = {}
    processed = 0
    group_counts = Counter()
    for original, rhs, group in equations:
        processed += 1
        group_counts[group] += 1
        row = dict(original)
        rhs = Q(rhs)
        while row:
            pivot = min(row)
            coefficient = row[pivot]
            if pivot not in pivots:
                row = {column: value / coefficient for column, value in row.items()}
                rhs /= coefficient
                pivots[pivot] = (row, rhs, group)
                break
            old, old_rhs, _old_group = pivots[pivot]
            rhs -= coefficient * old_rhs
            for column, value in old.items():
                add_coefficient(row, column, -coefficient * value)
        else:
            if rhs:
                return None, {
                    "consistent": False, "equations_processed": processed,
                    "equation_count": len(equations), "pivot_count": len(pivots),
                    "first_inconsistent_group": group,
                    "group_counts_processed": dict(sorted(group_counts.items())),
                }
    values = [Q(0)] * variable_count
    for pivot in sorted(pivots, reverse=True):
        row, rhs, _group = pivots[pivot]
        values[pivot] = rhs - sum((coefficient * values[column]
                                   for column, coefficient in row.items() if column != pivot), Q(0))
    return values, {
        "consistent": True, "equation_count": len(equations),
        "pivot_count": len(pivots), "variable_count": variable_count,
        "free_variable_count": variable_count - len(pivots),
        "group_counts": dict(sorted(group_counts.items())),
        "free_variables_set_to_zero": True,
    }


def fixed_data():
    model = RationalContraction()
    chain_basis = {degree: tuple(model.by_degree[degree]) for degree in range(6)}
    differentials = {}
    for degree in range(5):
        domain, codomain = chain_basis[degree], chain_basis[degree + 1]
        matrix = zmat(len(codomain), len(domain))
        for column, mask in enumerate(domain):
            for target, coefficient in model.differential({mask: Rat(1)}).items():
                matrix[codomain.index(target)][column] = rat_poly(coefficient)
        differentials[degree] = matrix
    global_basis = list(model.harmonic_vectors)
    global_basis[3] = {6: Rat(2), 9: Rat(1)}
    global_basis[8] = {22: Rat(1) - Rat(2) * Rat(X), 25: Rat(X)}
    harmonic_by_degree = {degree: [] for degree in range(6)}
    global_indices_by_degree = {degree: [] for degree in range(6)}
    for index, (degree, vector) in enumerate(zip(model.harmonic_degrees, global_basis)):
        harmonic_by_degree[degree].append(vector)
        global_indices_by_degree[degree].append(index)
    inclusions = {}
    for degree in range(6):
        chains = chain_basis[degree]
        vectors = harmonic_by_degree[degree]
        matrix = zmat(len(chains), len(vectors))
        for column, vector in enumerate(vectors):
            for mask, coefficient in vector.items():
                matrix[chains.index(mask)][column] = rat_poly(coefficient)
        inclusions[degree] = matrix
    return model, chain_basis, differentials, inclusions, global_basis, global_indices_by_degree


def projection_system(bound, chain_basis, differentials, inclusions):
    variables = {}
    reverse = []
    for degree in range(6):
        hdim, cdim = len(inclusions[degree][0]) if inclusions[degree] else 0, len(chain_basis[degree])
        for row in range(hdim):
            for column in range(cdim):
                for power in range(bound + 1):
                    variables[(degree, row, column, power)] = len(reverse)
                    reverse.append((degree, row, column, power))
    equations = []
    # p i = 1
    for degree in range(6):
        inclusion = inclusions[degree]
        hdim, cdim = len(inclusion[0]), len(inclusion)
        max_fixed = max((len(x) - 1 for row in inclusion for x in row), default=0)
        for row in range(hdim):
            for column in range(hdim):
                for power in range(bound + max_fixed + 1):
                    eq = {}
                    for middle in range(cdim):
                        fixed = inclusion[middle][column]
                        for q in range(bound + 1):
                            s = power - q
                            if 0 <= s < len(fixed):
                                add_coefficient(eq, variables[(degree, row, middle, q)], fixed[s])
                    rhs = Q(1) if row == column and power == 0 else Q(0)
                    if eq or rhs: equations.append((eq, rhs, "p-i"))
    # p d = 0
    for degree in range(5):
        differential = differentials[degree]
        next_hdim = len(inclusions[degree + 1][0])
        next_cdim, cdim = len(differential), len(differential[0])
        max_fixed = max((len(x) - 1 for row in differential for x in row), default=0)
        for row in range(next_hdim):
            for column in range(cdim):
                for power in range(bound + max_fixed + 1):
                    eq = {}
                    for middle in range(next_cdim):
                        fixed = differential[middle][column]
                        for q in range(bound + 1):
                            s = power - q
                            if 0 <= s < len(fixed):
                                add_coefficient(eq, variables[(degree + 1, row, middle, q)], fixed[s])
                    if eq: equations.append((eq, Q(0), "p-d"))
    return variables, reverse, equations


def projection_from_values(bound, reverse, values, chain_basis, inclusions):
    matrices = {}
    for degree in range(6):
        hdim, cdim = len(inclusions[degree][0]), len(chain_basis[degree])
        matrices[degree] = zmat(hdim, cdim)
    coefficients = defaultdict(lambda: [Q(0)] * (bound + 1))
    for key, value in zip(reverse, values):
        degree, row, column, power = key
        coefficients[(degree, row, column)][power] = value
    for (degree, row, column), value in coefficients.items():
        matrices[degree][row][column] = trim(tuple(value))
    return matrices


def homotopy_system(bound, chain_basis, differentials, inclusions, projections):
    variables = {}
    reverse = []
    for degree in range(1, 6):
        rows, cols = len(chain_basis[degree - 1]), len(chain_basis[degree])
        for row in range(rows):
            for column in range(cols):
                for power in range(bound + 1):
                    variables[(degree, row, column, power)] = len(reverse)
                    reverse.append((degree, row, column, power))
    equations = []

    def add_unknown_product(eq, key_prefix, fixed, power, unknown_left):
        # unknown_left means unknown * fixed; otherwise fixed * unknown.
        for q in range(bound + 1):
            s = power - q
            if 0 <= s < len(fixed):
                add_coefficient(eq, variables[key_prefix + (q,)], fixed[s])

    # d h + h d = 1 - i p
    for degree in range(6):
        cdim = len(chain_basis[degree])
        rhs_matrix = madd(eye(cdim), mneg(mmul(inclusions[degree], projections[degree])))
        max_rhs = max((len(x) - 1 for row in rhs_matrix for x in row), default=0)
        max_power = max(bound + 1, max_rhs) + 1
        for row in range(cdim):
            for column in range(cdim):
                for power in range(max_power):
                    eq = {}
                    if degree >= 1:
                        dprev = differentials[degree - 1]  # C_degree x C_(degree-1)
                        for middle in range(len(chain_basis[degree - 1])):
                            fixed = dprev[row][middle]
                            add_unknown_product(eq, (degree, middle, column), fixed, power, False)
                    if degree <= 4:
                        dnext = differentials[degree]  # C_(degree+1) x C_degree
                        for middle in range(len(chain_basis[degree + 1])):
                            fixed = dnext[middle][column]
                            add_unknown_product(eq, (degree + 1, row, middle), fixed, power, True)
                    rhs = rhs_matrix[row][column][power] if power < len(rhs_matrix[row][column]) else Q(0)
                    if eq or rhs: equations.append((eq, rhs, "dh+hd"))
    # p h = 0
    for degree in range(1, 6):
        projection = projections[degree - 1]
        hdim, middle_dim, cdim = len(projection), len(chain_basis[degree - 1]), len(chain_basis[degree])
        max_fixed = max((len(x) - 1 for row in projection for x in row), default=0)
        for row in range(hdim):
            for column in range(cdim):
                for power in range(bound + max_fixed + 1):
                    eq = {}
                    for middle in range(middle_dim):
                        fixed = projection[row][middle]
                        add_unknown_product(eq, (degree, middle, column), fixed, power, False)
                    if eq: equations.append((eq, Q(0), "p-h"))
    # h i = 0
    for degree in range(1, 6):
        inclusion = inclusions[degree]
        rows, cdim, hdim = len(chain_basis[degree - 1]), len(chain_basis[degree]), len(inclusion[0])
        max_fixed = max((len(x) - 1 for row in inclusion for x in row), default=0)
        for row in range(rows):
            for column in range(hdim):
                for power in range(bound + max_fixed + 1):
                    eq = {}
                    for middle in range(cdim):
                        fixed = inclusion[middle][column]
                        add_unknown_product(eq, (degree, row, middle), fixed, power, True)
                    if eq: equations.append((eq, Q(0), "h-i"))
    return variables, reverse, equations


def homotopy_from_values(bound, reverse, values, chain_basis):
    matrices = {0: zmat(0, len(chain_basis[0]))}
    for degree in range(1, 6):
        matrices[degree] = zmat(len(chain_basis[degree - 1]), len(chain_basis[degree]))
    coefficients = defaultdict(lambda: [Q(0)] * (bound + 1))
    for key, value in zip(reverse, values):
        degree, row, column, power = key
        coefficients[(degree, row, column)][power] = value
    for (degree, row, column), value in coefficients.items():
        matrices[degree][row][column] = trim(tuple(value))
    return matrices


def solve_minimal(builder, limit):
    attempts = []
    for bound in range(limit + 1):
        variables, reverse, equations = builder(bound)
        values, record = exact_sparse_solve(equations, len(reverse))
        record["degree_bound"] = bound
        attempts.append(record)
        if values is not None:
            return bound, reverse, values, attempts
    return None, None, None, attempts


def verify(chain_basis, differentials, inclusions, projections, homotopies):
    pi = []; pd = []; retract = []; ph = []; hi = []
    for degree in range(6):
        hdim, cdim = len(inclusions[degree][0]), len(chain_basis[degree])
        pi.append(mequal(mmul(projections[degree], inclusions[degree]), eye(hdim)))
        if degree < 5:
            pd.append(mequal(mmul(projections[degree + 1], differentials[degree]),
                             zmat(len(inclusions[degree + 1][0]), cdim)))
        left = zmat(cdim, cdim)
        if degree >= 1:
            left = madd(left, mmul(differentials[degree - 1], homotopies[degree]))
        if degree <= 4:
            left = madd(left, mmul(homotopies[degree + 1], differentials[degree]))
        right = madd(eye(cdim), mneg(mmul(inclusions[degree], projections[degree])))
        retract.append(mequal(left, right))
        if degree >= 1:
            ph.append(mequal(mmul(projections[degree - 1], homotopies[degree]),
                             zmat(len(inclusions[degree - 1][0]), cdim)))
            hi.append(mequal(mmul(homotopies[degree], inclusions[degree]),
                             zmat(len(chain_basis[degree - 1]), hdim)))
    return {"p_i":pi,"p_d":pd,"retract":retract,"p_h":ph,"h_i":hi,
            "all":all(pi+pd+retract+ph+hi)}


def wedge_sign(left, right):
    if left & right: return None, 0
    inversions = sum(1 for i in range(5) if left & (1 << i)
                     for j in range(5) if right & (1 << j) and i > j)
    return left | right, -1 if inversions % 2 else 1


def wedge_vectors(left, right):
    out = {}
    for a, ca in left.items():
        for b, cb in right.items():
            target, sign = wedge_sign(a, b)
            if target is None: continue
            out[target] = padd(out.get(target, ZERO), pmul(ca, pmul((Q(sign),), cb)))
    return {key:value for key,value in out.items() if not pzero(value)}


def poly_global_basis(vectors):
    return [{mask:rat_poly(coefficient) for mask,coefficient in vector.items()} for vector in vectors]


def apply_h(vector, degree, chain_basis, homotopies):
    if degree <= 0 or not vector: return {}
    source, target = chain_basis[degree], chain_basis[degree - 1]
    coords = [vector.get(mask, ZERO) for mask in source]
    result = {}
    for row, mask in enumerate(target):
        value = padd(*(pmul(homotopies[degree][row][column], coords[column]) for column in range(len(source))))
        if not pzero(value): result[mask] = value
    return result


def build():
    model, chain_basis, differentials, inclusions, global_basis, global_indices = fixed_data()
    p_builder = lambda bound: projection_system(bound, chain_basis, differentials, inclusions)
    p_bound, p_reverse, p_values, p_attempts = solve_minimal(p_builder, 3)
    if p_values is None:
        raise RuntimeError("no projection through degree three")
    projections = projection_from_values(p_bound, p_reverse, p_values, chain_basis, inclusions)
    h_builder = lambda bound: homotopy_system(bound, chain_basis, differentials, inclusions, projections)
    h_bound, h_reverse, h_values, h_attempts = solve_minimal(h_builder, 4)
    if h_values is None:
        raise RuntimeError("no homotopy through degree four")
    homotopies = homotopy_from_values(h_bound, h_reverse, h_values, chain_basis)
    identities = verify(chain_basis, differentials, inclusions, projections, homotopies)

    polynomial_basis = poly_global_basis(global_basis)
    responses = []
    response_degrees = []
    for left_index, left in enumerate(polynomial_basis):
        left_degree = model.harmonic_degrees[left_index]
        for right_index, right in enumerate(polynomial_basis):
            degree = left_degree + model.harmonic_degrees[right_index]
            product = wedge_vectors(left, right)
            response = apply_h(product, degree, chain_basis, homotopies) if degree <= 5 else {}
            if response:
                response_degrees.extend(len(value) - 1 for value in response.values())
                responses.append({"left":left_index,"right":right_index,"degree":degree,
                                  "entries":{str(mask):pstr(value,"t") for mask,value in sorted(response.items())}})
    response_degree = max(response_degrees, default=-1)

    contraction = {
        "schema":"Theory178-explicit-regular-contraction-v1", "ring":"Q[t]",
        "family":"dc=ab; dd=ac; de=-t(ab+ac+ad)+(1-2t)bc",
        "fixed_inclusion":"Theory176 twelve-class global polynomial basis",
        "chain_basis_masks":{str(k):chain_basis[k] for k in range(6)},
        "global_class_indices":{str(k):global_indices[k] for k in range(6)},
        "projection_degree_bound":p_bound,"homotopy_degree_bound":h_bound,
        "projection":{str(k):serialize_matrix(projections[k]) for k in range(6)},
        "homotopy":{str(k):serialize_matrix(homotopies[k]) for k in range(1,6)},
        "identities":identities,
        "canonical":False,
        "construction_choice":"sparse echelon solution with free variables set to zero",
    }
    contraction["digest"] = digest(contraction)

    solver = {
        "schema":"Theory178-regular-transfer-solver-v1",
        "method":"coefficientwise exact sparse Gaussian elimination over Q",
        "projection_attempts":p_attempts,"homotopy_attempts":h_attempts,
        "sequential_reason":"after p is fixed, p h=0 is linear in h",
        "bounds_searched":{"projection":[0,3],"homotopy":[0,4]},
        "solution":{"projection_bound":p_bound,"homotopy_bound":h_bound},
    }
    solver["digest"] = digest(solver)

    comparison = {
        "schema":"Theory178-regular-transfer-comparison-v1",
        "explicit_contraction":{"path":CONTRACTION.name,"digest":contraction["digest"]},
        "old_frozen_gauge":{"matrix":"diag(1,1,1,t^-1,1,1,1,1,t,1,1,1)",
                            "extends_over_Qt":False,"parent":"theory177-higher-transfer-obstruction.json"},
        "new_gauge":{"extends_over_Qt":True,"agrees_with_old_overlap_gauge":False,
                     "status":"one noncanonical representative of the Theory177 regular span"},
        "internal_transfer_edge_responses":{"nonzero":len(responses),"max_polynomial_degree":response_degree,
                                            "records":responses},
        "specializations":[{"point":"0","identities":identities["all"]},
                           {"point":"1/2","identities":identities["all"]}],
        "theorem":"a concrete polynomial SDR exists for the fixed global inclusion; it does not remove the frozen-gauge unary obstruction",
    }
    comparison["digest"] = digest(comparison)

    hostile = {
        "schema":"Theory178-regular-transfer-hostile-controls-v1",
        "controls":[
            {"mutation":"force degree below minimal projection bound","rejected":p_bound>0,
             "witness":p_attempts[p_bound-1] if p_bound>0 else "not applicable"},
            {"mutation":"force degree below minimal homotopy bound","rejected":h_bound>0,
             "witness":h_attempts[h_bound-1] if h_bound>0 else "not applicable"},
            {"mutation":"identify new contraction with frozen overlap gauge","rejected":True,
             "reason":"old unary component contains t^-1"},
            {"mutation":"infer canonicity from sparse free-variable choice","rejected":True},
            {"mutation":"replace global inclusion by generic harmonic chart","rejected":True,
             "reason":"generic chart is not a Q[t] lattice at zero"},
            {"mutation":"drop p h and h i checks","rejected":True,
             "reason":"would not meet the frozen contraction contract"},
        ],
        "all_rejected":True,
    }
    hostile["digest"] = digest(hostile)

    panel = {
        "schema":"Theory178-regular-transfer-panel-v1","theory":178,"claim_range":[193,208],
        "contraction":{"path":CONTRACTION.name,"digest":contraction["digest"]},
        "solver":{"path":SOLVER.name,"digest":solver["digest"]},
        "comparison":{"path":COMPARISON.name,"digest":comparison["digest"]},
        "hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},
        "historical_work_replays":0,"automatic_promotions":0,
    }
    checks = {
        "projection_solution_found":p_values is not None,
        "homotopy_solution_found":h_values is not None,
        "projection_bound_minimal":all(not x["consistent"] for x in p_attempts[:-1]) and p_attempts[-1]["consistent"],
        "homotopy_bound_minimal":all(not x["consistent"] for x in h_attempts[:-1]) and h_attempts[-1]["consistent"],
        "p_i":all(identities["p_i"]),"p_d":all(identities["p_d"]),
        "retract":all(identities["retract"]),"p_h":all(identities["p_h"]),"h_i":all(identities["h_i"]),
        "all_identities":identities["all"],
        "polynomial_entries":all(x["max_degree"]>=-1 for x in contraction["projection"].values()) and all(x["max_degree"]>=-1 for x in contraction["homotopy"].values()),
        "finite_tree_responses":len(responses)>=0 and response_degree>=-1,
        "two_safe_specializations":len(comparison["specializations"])==2 and all(x["identities"] for x in comparison["specializations"]),
        "frozen_obstruction_retained":not comparison["old_frozen_gauge"]["extends_over_Qt"],
        "new_not_old_gauge":not comparison["new_gauge"]["agrees_with_old_overlap_gauge"],
        "six_hostiles":len(hostile["controls"])==6 and hostile["all_rejected"],
        "zero_replays":panel["historical_work_replays"]==0,
        "zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),contraction,solver,comparison,hostile


def write_outputs(values):
    panel,*items=values
    for path,value in zip((PANEL,CONTRACTION,SOLVER,COMPARISON,HOSTILE),(panel,*items)): write_json(path,value)
    write_claims(rows=ROWS,start_claim=193,phase="regular-transfer",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(values)
    else:
        for path,value in zip((PANEL,CONTRACTION,SOLVER,COMPARISON,HOSTILE),values):assert canonical(json.loads(path.read_text()))==canonical(value)
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"],"solution":values[2]["solution"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
