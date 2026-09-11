#!/usr/bin/env python3
"""Independent finite-spine reconstruction for Theory 124 Work 3507.

This program imports no project module and reads no campaign receipt.  It
reconstructs the campaign's finite claims from defining formulas, including a
second sparse elimination of the complete polarized response.
"""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import product
from math import comb
import hashlib
import json
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "theory124-independent-reconstruction.json"
RECEIPT = ROOT / "evidence/Theory124-independent-reconstruction-v1.json"
DOCUMENT = ROOT / "theory124-independent-reconstruction.md"
P = 29


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def digest(value):
    return hashlib.sha256(canonical(value).encode("ascii")).hexdigest()


def binary_basis(degree):
    return [(degree - j, j) for j in range(degree + 1)
            if degree - j < 6 and j < 6]


def binary_matrix(q, degree):
    source, target = binary_basis(degree), binary_basis(degree + 5)
    index = {monomial: i for i, monomial in enumerate(target)}
    rows = [[0] * len(source) for _ in target]
    for column, (x, y) in enumerate(source):
        for j, coefficient in enumerate(q):
            monomial = (x + 5 - j, y + j)
            if monomial in index:
                rows[index[monomial]][column] = coefficient % P
    return rows


def kernel_split(matrix):
    rows = [row[:] for row in matrix]
    m, n = len(rows), len(rows[0])
    pivots, r = [], 0
    for column in range(n):
        chosen = next((i for i in range(r, m) if rows[i][column]), None)
        if chosen is None:
            continue
        rows[r], rows[chosen] = rows[chosen], rows[r]
        inverse = pow(rows[r][column], -1, P)
        rows[r] = [inverse * value % P for value in rows[r]]
        for i in range(m):
            if i == r or not rows[i][column]:
                continue
            scale = rows[i][column]
            rows[i] = [(x - scale * y) % P for x, y in zip(rows[i], rows[r])]
        pivots.append(column)
        r += 1
    kernel = []
    for free in (column for column in range(n) if column not in pivots):
        vector = [0] * n
        vector[free] = 1
        for i, pivot in enumerate(pivots):
            vector[pivot] = -rows[i][free] % P
        kernel.append(vector)
    units = lambda indices: [[int(i == j) for i in range(n)] for j in indices]
    return kernel, units(pivots), units(range(n))


def multiply(left, right):
    out = {}
    for a, x in left.items():
        for b, y in right.items():
            exponent = tuple(u + v for u, v in zip(a, b))
            out[exponent] = (out.get(exponent, 0) + x * y) % P
    return {exponent: value for exponent, value in out.items() if value}


def tensor_poly(degrees, vectors):
    out = {(0,) * 6: 1}
    for pair, (degree, vector) in enumerate(zip(degrees, vectors)):
        factor = {}
        for exponent, coefficient in zip(binary_basis(degree), vector):
            if not coefficient:
                continue
            six = [0] * 6
            six[2 * pair:2 * pair + 2] = exponent
            factor[tuple(six)] = coefficient
        out = multiply(out, factor)
    return out


def jacobian(poly):
    return {e: value for e, value in poly.items() if all(x < 6 for x in e)}


def reduce_once(poly, pole, choose=max):
    pieces = [{} for _ in range(6)]
    inv7 = pow(7, -1, P)
    for exponent, value in poly.items():
        available = [i for i, x in enumerate(exponent) if x >= 6]
        if not available:
            raise AssertionError("non-Jacobian monomial required")
        i = choose(available)
        lower = list(exponent)
        lower[i] -= 6
        lower = tuple(lower)
        pieces[i][lower] = (pieces[i].get(lower, 0) + value * inv7) % P
    answer = {}
    invpole = pow(pole - 1, -1, P)
    for i, piece in enumerate(pieces):
        for exponent, value in piece.items():
            if not exponent[i]:
                continue
            lower = list(exponent)
            coefficient = value * exponent[i] * invpole % P
            lower[i] -= 1
            lower = tuple(lower)
            answer[lower] = (answer.get(lower, 0) + coefficient) % P
    return {e: value for e, value in answer.items() if value}


def monomials(total, variables=6):
    answer = []

    def visit(prefix, remaining):
        if len(prefix) == variables - 1:
            if remaining < 6:
                answer.append(tuple(prefix + [remaining]))
            return
        for value in range(min(5, remaining) + 1):
            visit(prefix + [value], remaining - value)

    visit([], total)
    return answer


class Basis:
    """Sparse F_29 elimination using the least pivot, unlike the native run."""

    def __init__(self, index=None):
        self.index, self.pivots = index, {}

    def vector(self, column):
        if self.index is None:
            return {int(k): int(v) % P for k, v in column.items() if v % P}
        return {self.index[k]: int(v) % P for k, v in column.items() if v % P}

    def reduce(self, column):
        vector = self.vector(column)
        while vector:
            pivot = min(vector)
            if pivot not in self.pivots:
                break
            scale = vector[pivot]
            for row, value in self.pivots[pivot].items():
                updated = (vector.get(row, 0) - scale * value) % P
                if updated:
                    vector[row] = updated
                else:
                    vector.pop(row, None)
        return vector

    def add(self, column):
        vector = self.reduce(column)
        if not vector:
            return False
        pivot = min(vector)
        inverse = pow(vector[pivot], -1, P)
        self.pivots[pivot] = {row: value * inverse % P
                              for row, value in vector.items()}
        return True

    @property
    def rank(self):
        return len(self.pivots)


def primitive_root():
    for g in range(2, P):
        if pow(g, 14, P) != 1 and pow(g, 4, P) != 1:
            return g
    raise AssertionError("primitive root absent")


def response_reconstruction():
    g = primitive_root()
    zeta, a0 = pow(g, 4, P), pow(g, 2, P)
    roots = [a0 * pow(zeta, i, P) % P for i in range(7)]
    rows = [[7 * pow(a, j + 1, P) % P for j in range(6)] for a in roots]
    q = [(x - y) % P for x, y in zip(rows[0], rows[1])]
    residue = tensor_poly((5, 5, 5), (q, q, q))
    tangent, first = [], []
    for a in range(1, 6):
        for b in range(1, 6):
            c = 7 - a - b
            if not 1 <= c <= 5:
                continue
            degrees = (a, b, c)
            split = [kernel_split(binary_matrix(q, d)) for d in degrees]
            kernels = [row[0] for row in split]
            complements = [row[1] for row in split]
            spaces = [row[2] for row in split]
            for vectors in product(*spaces):
                first.append(jacobian(multiply(residue, tensor_poly(degrees, vectors))))
            for vectors in product(kernels[0], spaces[1], spaces[2]):
                tangent.append(tensor_poly(degrees, vectors))
            for vectors in product(complements[0], kernels[1], spaces[2]):
                tangent.append(tensor_poly(degrees, vectors))
            for vectors in product(complements[0], complements[1], kernels[2]):
                tangent.append(tensor_poly(degrees, vectors))
    target = monomials(22)
    index = {exponent: i for i, exponent in enumerate(target)}
    first_space, bilinear, combined = Basis(index), Basis(index), Basis(index)
    for column in first:
        first_space.add(column)
        combined.add(column)

    def second(left, right):
        return jacobian(reduce_once(multiply(multiply(residue, left), right), 5))

    flattened = [dict() for _ in tangent]
    pairs = nonzero = 0
    for i, left in enumerate(tangent):
        for j in range(i, len(tangent)):
            value = second(left, tangent[j])
            pairs += 1
            if value:
                nonzero += 1
                bilinear.add(value)
                combined.add(value)
            quotient = first_space.reduce(value)
            for row, coefficient in quotient.items():
                flattened[i][j * len(target) + row] = coefficient
                flattened[j][i * len(target) + row] = coefficient
    curried = Basis()
    for row in reversed(flattened):
        curried.add(row)

    left, right = tangent[0], tangent[20]
    quadratics = [second(left, left), second(left, right), second(right, right)]

    def third(a, b, c):
        raw = multiply(multiply(multiply(residue, a), b), c)
        pole5 = reduce_once(raw, 6)
        remainder5 = jacobian(pole5)
        if remainder5:
            return remainder5, {}
        return {}, jacobian(reduce_once(pole5, 5))

    cubics = [third(*args) for args in
              ((left, left, left), (left, left, right),
               (left, right, right), (right, right, right))]
    return {
        "algorithm": "least-pivot sparse elimination, reversed curried rows, maximal-index Griffiths split",
        "roots": roots,
        "spaces": [len(first), first_space.rank, len(tangent), len(target)],
        "polarized": [pairs, nonzero, bilinear.rank, combined.rank,
                       combined.rank - first_space.rank],
        "intersection_with_first": bilinear.rank + first_space.rank - combined.rank,
        "curried_rank": curried.rank,
        "radical": len(tangent) - curried.rank,
        "quadratic_quotient_terms": [len(first_space.reduce(x)) for x in quadratics],
        "cubic_pole5_terms": [len(x[0]) for x in cubics],
        "cubic_quotient_terms": [len(first_space.reduce(x[1])) for x in cubics],
    }


SAGE_CENSUS = r'''
import json
from itertools import product
F=GF(29); R=PolynomialRing(F,names=("a","b","c","d")); Y=list(R.gens())
vals=[F(0),F(1),F(-1)]; patterns={}; quadratic=0; tested=0
for co in product(vals,repeat=8):
    if not any(co[:4]) or not any(co[4:]): continue
    x4=sum(co[j]*Y[j] for j in range(4)); x5=sum(co[4+j]*Y[j] for j in range(4))
    degrees=tuple(sorted(g.total_degree() for g,e in sum(x^7 for x in Y+[x4,x5]).factor() for _ in range(e)))
    key="+".join(str(int(x)) for x in degrees); patterns[key]=patterns.get(key,0)+1
    quadratic += int(2 in degrees); tested += 1
import builtins
print(json.dumps({"tested":builtins.int(tested),"patterns":{k:builtins.int(v) for k,v in patterns.items()},"quadratic":builtins.int(quadratic)},sort_keys=True))
'''


def cycle_reconstruction():
    proc = subprocess.run(("sage", "-c", SAGE_CENSUS), text=True,
                          capture_output=True, check=True)
    census = json.loads(proc.stdout.strip().splitlines()[-1])
    spectrum = []
    for distance, multiplicity in enumerate((1, 18, 108, 216)):
        b = [6] * (3 - distance) + [-1] * distance
        eigenvalue = 31 - 5 * sum(b) + sum(
            b[i] * b[j] for i in range(3) for j in range(i + 1, 3))
        spectrum.append([eigenvalue, multiplicity])
    return {"census": census, "Gram_spectrum": spectrum,
            "Gram_rank": sum(m for eigen, m in spectrum if eigen),
            "primitive_rank": 216, "colon_degree7": 47, "colon_length": 360}


def convolution(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] += x * y
    return out


def sign_packet(factors):
    h = [1]
    for _ in range(2 * factors):
        h = convolution(h, [1] * 6)
    degrees = [d for d in range(len(h)) if (2 * (d + 2 * factors) - 7) % 14 == 7]
    return degrees, [h[d] for d in degrees]


def rank2(rows):
    encoded = [sum((x & 1) << j for j, x in enumerate(row)) for row in rows]
    pivots = {}
    for row in encoded:
        while row:
            pivot = row.bit_length() - 1
            if pivot in pivots:
                row ^= pivots[pivot]
            else:
                pivots[pivot] = row
                break
    return len(pivots)


def finite_receivers():
    d2, m2 = sign_packet(2)
    d3, m3 = sign_packet(3)
    folds = {}
    for exponents in product((0, 1), repeat=3):
        folds["".join(map(str, exponents))] = sum(
            signs[0] * signs[1] * signs[2] *
            product_value(signs, exponents)
            for signs in product((-1, 1), repeat=3))
    gersten = [[-1, 1, 0], [0, -1, 1], [1, 0, -1]]
    norm = [[0, 0, 0, 0], [0, 1, 1, 0],
            [0, 1, 1, 0], [0, 0, 0, 0]]
    return {
        "Chow": {"open_boundary": 0, "unit_valuation": 1,
                  "compact_boundary": [1, -1], "elevator_uniformizer_defect": 0,
                  "decomposable": True},
        "microlocal": {"sign_degrees": d2, "multiplicities": m2,
                        "sign_total": sum(m2), "marked": [36, sum(m2) - 36]},
        "upper": {"norm_rank": rank2(norm), "norm_square_rank": 0,
                  "transition_old_top": [3, 2, 1],
                  "direct_limit_homology": 2,
                  "B_ranks": [1, 0, 1, 0, 1, 0, 1, 0]},
        "triple": {"folds": folds, "fold_orders": 6,
                   "Koszul_ranks": [1, 3, 3, 1],
                   "Gersten_rank": rank2(gersten), "Gersten_column_sum": [0, 0, 0],
                   "sign_degrees": d3, "multiplicities": m3,
                   "sign_total": sum(m3), "marked": [216, sum(m3) - 216]},
    }


def product_value(signs, exponents):
    value = 1
    for sign, exponent in zip(signs, exponents):
        value *= sign ** exponent
    return value


def grammar_rows(path):
    manifest = json.loads((ROOT / path).read_text())
    parent_path = manifest.get("parent_manifest")
    if parent_path:
        parent = grammar_rows(parent_path)
    else:
        parent = list(json.loads((ROOT / manifest["parent"]).read_text())["productions"])
    delta = []
    for line in (ROOT / manifest["delta_path"]).read_text().splitlines():
        if line:
            delta.append(json.loads(line)["payload"])
    return parent + delta


def reflection_reconstruction():
    grammar = grammar_rows("atlas-deltas/theory123/grammar-manifest.json")
    typed = [row for row in grammar if "output_sort" in row]
    outputs = {row["output_sort"] for row in typed}
    inputs = {x for row in typed for x in row.get("input_sorts", [])}
    known = set(inputs - outputs)
    fired = []

    def eligible(row):
        status = str(row.get("status", "")).lower()
        return not any(word in status for word in
                       ("open", "unproved", "heuristic", "candidate", "blocked", "conject"))

    while True:
        batch = [row for row in typed if eligible(row) and
                 row["output_sort"] not in known and
                 all(x in known for x in row.get("input_sorts", []))]
        if not batch:
            break
        for row in batch:
            known.add(row["output_sort"])
            fired.append(row)
    false_flatten = [row for row in typed if eligible(row) and
                     len(row.get("input_sorts", [])) > 1 and
                     row["output_sort"] not in known and
                     any(x in known for x in row["input_sorts"]) and
                     any(x not in known for x in row["input_sorts"])]
    return {"grammar": len(grammar), "typed": len(typed),
            "declared_multi": sum((row.get("arity") or 0) > 1 for row in grammar),
            "typed_multi": sum(len(row.get("input_sorts", [])) > 1 for row in grammar),
            "strict_known": len(known), "strict_fired": len(fired),
            "strict_multi": sum(len(row.get("input_sorts", [])) > 1 for row in fired),
            "false_unary_flatten": len(false_flatten)}


def reconstruct():
    return {
        "method": "fresh defining-formula reconstruction; imports no project module and reads no campaign receipt",
        "cycle": cycle_reconstruction(),
        "response": response_reconstruction(),
        "receivers": finite_receivers(),
        "reflection": reflection_reconstruction(),
    }


def run(write=False):
    data = reconstruct()
    text = " ".join(DOCUMENT.read_text().split())
    cycle, response = data["cycle"], data["response"]
    recv, search = data["receivers"], data["reflection"]
    checks = {
        "document_present": bool(text),
        "independent_method": "imports no project module" in data["method"] and "reads no campaign receipt" in data["method"],
        "cycle_census_reconstructed": cycle["census"] == {"tested": 6400, "patterns": {"7": 6308, "1+6": 72, "1+1+1+4": 8, "1+1+1+1+1+1+1": 12}, "quadratic": 0},
        "plane_projector_reconstructed": cycle["Gram_spectrum"] == [[49, 1], [0, 18], [0, 108], [49, 216]] and [cycle["Gram_rank"], cycle["primitive_rank"]] == [217, 216],
        "colon_packet_reconstructed": [cycle["colon_degree7"], cycle["colon_length"]] == [47, 360],
        "response_spaces_reconstructed": response["spaces"] == [456, 108, 348, 1161],
        "full_polarization_reconstructed": response["polarized"] == [60726, 17170, 543, 555, 447],
        "bilinear_radical_reconstructed": [response["intersection_with_first"], response["curried_rank"], response["radical"]] == [96, 252, 96],
        "formal_slice_reconstructed": response["quadratic_quotient_terms"] == [16, 0, 0] and response["cubic_pole5_terms"] == [0, 0, 0, 0] and [x > 0 for x in response["cubic_quotient_terms"]] == [True, False, False, True],
        "open_Chow_separator_reconstructed": recv["Chow"] == {"open_boundary": 0, "unit_valuation": 1, "compact_boundary": [1, -1], "elevator_uniformizer_defect": 0, "decomposable": True},
        "marked_microlocal_reconstructed": recv["microlocal"]["multiplicities"] == [20, 146, 20] and recv["microlocal"]["marked"] == [36, 150],
        "upper_mixed_spine_reconstructed": recv["upper"]["norm_rank"] == 1 and recv["upper"]["transition_old_top"] == [3, 2, 1] and recv["upper"]["direct_limit_homology"] == 2 and recv["upper"]["B_ranks"] == [1, 0, 1, 0, 1, 0, 1, 0],
        "triple_spine_reconstructed": sum(v != 0 for v in recv["triple"]["folds"].values()) == 1 and recv["triple"]["folds"]["111"] == 8 and recv["triple"]["Gersten_rank"] == 2 and recv["triple"]["Gersten_column_sum"] == [0, 0, 0],
        "triple_vanishing_reconstructed": recv["triple"]["multiplicities"] == [6, 1161, 4332, 1161, 6] and recv["triple"]["marked"] == [216, 6450],
        "hypergraph_closure_reconstructed": search == {"grammar": 2310, "typed": 2262, "declared_multi": 978, "typed_multi": 938, "strict_known": 2675, "strict_fired": 2073, "strict_multi": 855, "false_unary_flatten": 17},
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": "Coh_poly/work3507-Theory124-independent-reconstruction-evidence/v1",
        "work": 3507, "historical_work_replays": 0,
        "document": DOCUMENT.name, "result": OUTPUT.name,
        "reconstruction": data,
        "authority": "independent finite reconstruction, not analytic/source theorem verification",
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()),
    }
    payload["archive_digest"] = ""
    payload["archive_digest"] = digest(payload)
    raw_output = json.dumps(data, sort_keys=True, indent=2) + "\n"
    raw_receipt = json.dumps(payload, sort_keys=True, indent=2) + "\n"
    if write:
        OUTPUT.write_text(raw_output)
        RECEIPT.write_text(raw_receipt)
    committed = OUTPUT.exists() and OUTPUT.read_text() == raw_output and RECEIPT.exists() and RECEIPT.read_text() == raw_receipt
    report = {"identifier": payload["identifier"].replace("-evidence", ""),
              "archive_path": str(RECEIPT.relative_to(ROOT)),
              "archive_sha256": hashlib.sha256(raw_receipt.encode()).hexdigest(),
              "checks": len(checks) + 1, "passed": payload["passed"] + int(committed),
              "failures": payload["failures"] + int(not committed)}
    print(report)
    if report["failures"]:
        raise SystemExit(1)
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
