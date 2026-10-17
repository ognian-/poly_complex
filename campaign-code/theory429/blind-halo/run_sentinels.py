#!/usr/bin/env python3
"""Independent, source-free, bounded guard controls for a preparatory halo.

This checks elementary hostile examples and frozen client coverage. It does not
search the atlas, replay earlier campaign computations, or test a native receiver.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from math import lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLIENTS = ("classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def matrix_subtract(left, right):
    return [[a-b for a,b in zip(x,y)] for x,y in zip(left,right)]


def calculate():
    baseline = json.loads((HERE / "baseline-v1.json").read_text())
    pins = []
    specs = {}
    for row in baseline["input_pins"]:
        data = (HERE / row["snapshot"]).read_bytes()
        actual = hashlib.sha256(data).hexdigest()
        assert actual == row["sha256"], row["path"]
        pins.append({"path": row["path"], "sha256": actual, "snapshot_bytes_verified": True})
        if row["path"].startswith("benchmark-clients/") and "manifest" not in row["path"]:
            spec = json.loads(data)
            specs[spec["client_id"]] = spec
    assert set(specs) == set(CLIENTS)
    ids = [x["id"] for c in CLIENTS for x in specs[c]["hard_obligations"]]
    assert len(ids) == len(set(ids)) == 15
    assert all(x["status"] == "open" for c in CLIENTS for x in specs[c]["hard_obligations"])
    assert all(specs[c]["automatic_promotions"] == 0 for c in CLIENTS)

    # An abstract rational cycle-class carrier with explicitly declared
    # effective submonoid. This is a guard witness, not a geometric variety.
    e = (1,0)
    negative_e = (-1,0)
    norm = lambda v: sum(x*x for x in v)
    assert norm(e) == norm(negative_e) == 1
    effective = lambda v: v[1] == 0 and v[0] >= 0
    assert effective(e) and not effective(negative_e)
    assert e[1] == 0 and (0,1)[1] != 0
    hodge = {
        "control_id": "T429-BLIND-HODGE-EFFECTIVITY-SPAN",
        "scope": "abstract Q^2 carrier with declared effective monoid N*(1,0); no native geometric claim",
        "positive_norms": [norm(e), norm(negative_e)],
        "effective_membership": [effective(e), effective(negative_e)],
        "signed_family_Q_rank": 1,
        "declared_target_Q_dimension": 2,
        "outside_span_witness": [0,1],
        "falsified_relaxations": ["positive norm or signed class identity supplies effectivity", "a nonzero family spans the full declared target"],
        "check": "passed",
    }

    # Positive-definite matrices with identical diagonal, plus equal 8-jets.
    A = [[Fraction(1),Fraction(0)],[Fraction(0),Fraction(1)]]
    B = [[Fraction(1),Fraction(1,2)],[Fraction(1,2),Fraction(1)]]
    det = lambda M: M[0][0]*M[1][1]-M[0][1]*M[1][0]
    assert [A[i][i] for i in range(2)] == [B[i][i] for i in range(2)]
    assert det(A) == 1 and det(B) == Fraction(3,4)
    assert A[0][1] != B[0][1]
    f = [0,1]+[0]*8
    g = [0,1]+[0]*7+[1]
    assert f[:9] == g[:9] and f[9] != g[9]
    kahler = {
        "control_id": "T429-BLIND-KAHLER-OFFDIAGONAL-JET",
        "scope": "rational response matrices and polynomials; no native categorical realization",
        "same_diagonal": [1,1],
        "determinants": [str(det(A)),str(det(B))],
        "offdiagonal_entries": [str(A[0][1]),str(B[0][1])],
        "polynomials": ["t", "t+t^9"],
        "identical_jet_through_degree": 8,
        "first_differing_coefficient_degree": 9,
        "falsified_relaxations": ["diagonal positive response fixes off-diagonal response", "finite jet equality supplies nonlinear identity"],
        "check": "passed",
    }

    # Two C2 actions on equal-dimensional, zero-differential complexes. The
    # proposed identity is a chain map but fails the action equation.
    rho_source = [[0,1],[1,0]]
    rho_target = [[1,0],[0,-1]]
    defect = matrix_subtract(rho_source,rho_target)
    assert defect == [[-1,1],[1,1]]
    assert any(x != 0 for row in defect for x in row)
    lie = {
        "control_id": "T429-BLIND-LIE-ACTION-DEFECT",
        "scope": "C2 actions on two Q^2 zero-differential complexes; no building or arithmetic lattice",
        "source_generator": rho_source,
        "target_generator": rho_target,
        "proposed_map": [[1,0],[0,1]],
        "chain_defect": [[0,0],[0,0]],
        "F_rho_source_minus_rho_target_F": defect,
        "falsified_relaxations": ["chain compatibility and equal dimensions imply equivariance"],
        "nonclaim": "This rejects the proposed identity, not all intertwiners between these actions.",
        "check": "passed",
    }

    # Image(Q tensor_Z product Z -> product Q) has a common denominator.
    # For x_n=1/n and every D>=1, component n=D+1 has D*x_n nonintegral.
    finite_bounds = [1,2,4,8,16]
    denominators = [lcm(*range(1,n+1)) for n in finite_bounds]
    assert denominators == [1,2,12,840,720720]
    for D in range(1,65):
        assert Fraction(D,D+1).denominator != 1
    condensed = {
        "control_id": "T429-BLIND-COND-UNIFORM-DENOMINATOR",
        "scope": "ordinary Z-modules and ordinary tensor; no conclusion about a named completed solid category",
        "map": "Q tensor_Z product_(n>=1) Z -> product_(n>=1) Q",
        "target_sequence": "x_n=1/n",
        "finite_truncation_lengths": finite_bounds,
        "finite_common_denominators": denominators,
        "finite_denominator_checks": 64,
        "general_separation_argument": "Each tensor is a finite sum, hence all image coordinates admit one positive denominator D. At n=D+1, D*x_n=D/(D+1) is nonintegral. Thus x is outside the image although every finite truncation is inside.",
        "falsified_relaxations": ["every finite-stage comparison gives the infinite tensor/product comparison without a uniformity guard"],
        "check": "passed",
    }
    return {
        "schema": "Theory429PreparatoryBlindSentinelChecks-v1",
        "scope": "source-free exact elementary hostile controls and frozen-spec coverage",
        "automatic_promotions": 0,
        "client_count": len(specs),
        "hard_obligation_count": len(ids),
        "hard_obligations_open": len(ids),
        "hard_discharges": [],
        "new_frontier_delta_evaluated": False,
        "atlas_search_invoked": False,
        "historical_computations_replayed": False,
        "native_receiver_checks_claimed": False,
        "snapshot_integrity": pins,
        "controls": {"classical-hodge":hodge,"categorical-kahler":kahler,"discrete-lie":lie,"condensed-perfectoid":condensed},
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = calculate()
    target = HERE / "exact-checks-v1.json"
    output = json.dumps(result,indent=2,sort_keys=True)+"\n"
    if args.check or target.exists():
        assert target.read_text() == output, "frozen output differs; create a new version"
    else:
        target.write_text(output)
    print(json.dumps({"checks":"passed","clients":4,"hard_obligations_open":15,"automatic_promotions":0,"output_sha256":hashlib.sha256(output.encode()).hexdigest()}))


if __name__ == "__main__":
    main()
