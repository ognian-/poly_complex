#!/usr/bin/env python3
"""Fresh bounded receiver-guard controls; no atlas promotion or search claim."""
from __future__ import annotations

from fractions import Fraction
from hashlib import sha256
from itertools import permutations
from math import gcd
from pathlib import Path
import json
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = "9ff0c6209d766bea891be86ec9c953f3d5268a53"
CONFIG = "theory431-search-current-v1.json"
CONFIG_SHA = "89b49af2b04bf6bec1c1899cbe9dc2bbfbfd3b3ce78cf9ceeb627896eb7cb5a2"


def pin(path):
    data = (ROOT / path).read_bytes()
    baseline_data = subprocess.check_output(["git", "show", f"{BASELINE}:{path}"], cwd=ROOT)
    assert data == baseline_data, f"Changed baseline input: {path}"
    return {"path": path, "bytes": len(data), "sha256": sha256(data).hexdigest()}


def write(name, data):
    (OUT / name).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def hodge_control():
    j = [[0, 1], [-1, 0]]
    rows = []
    for d in (1, 2, 3, 5, 7):
        inclusion = [[d, 0], [0, 1]]
        restricted = mul(mul(transpose(inclusion), j), inclusion)
        inverse = [[Fraction(1, d), 0], [0, 1]]
        assert mul(mul(transpose(inverse), restricted), inverse) == j
        assert det(restricted) == d*d
        rows.append({
            "index": d, "inclusion_matrix": inclusion,
            "restricted_alternating_form": restricted,
            "determinant": det(restricted),
            "rational_isometry_matrix": [[str(x) for x in row] for row in inverse],
            "rational_isometry_checked": True,
            "integral_unimodular_isometry_possible": d == 1,
            "exact_obstruction": None if d == 1 else "det(U^t E U)=det(E) for det(U)=+-1, whereas det(J)=1",
        })
    return {"control": "index_changed_integral_polarization", "cases": rows,
            "bound": "rank two, five declared indices; determinant obstruction is exact for each case",
            "nonclaim": "No named variety, algebraic cycle, CM period comparison, or effectivity assertion is constructed."}


def kahler_control():
    rows = []
    for n in (8, 9, 12):
        units = [u for u in range(n) if gcd(u, n) == 1]
        pairs = []
        for a in units:
            for b in units:
                witnesses = [u for u in units if (a*u*u-b) % n == 0]
                # Every automorphism of Z/n is multiplication by one of these units.
                assert all((a*(u*x)*(u*y)-b*x*y) % n == 0
                           for u in witnesses for x in range(n) for y in range(n))
                pairs.append({"a": a, "b": b, "isometry_units": witnesses,
                              "isometric": bool(witnesses)})
        rows.append({"modulus": n, "units": units, "pair_cases": pairs,
                     "rationalized_two_term_complex": f"[Q --{n}--> Q] is acyclic",
                     "integral_cokernel": f"Z/{n}",
                     "linking_form": "lambda_a(x,y)=a*x*y/n modulo Z"})
    n8 = rows[0]["pair_cases"]
    assert next(r for r in n8 if r["a"] == 1 and r["b"] == 3)["isometric"] is False
    n9 = rows[1]["pair_cases"]
    assert next(r for r in n9 if r["a"] == 1 and r["b"] == 4)["isometric"] is True
    return {"control": "torsion_linking_form_not_determined_by_rational_complex",
            "cases": rows, "bound": "all unit coefficients and all cyclic-group automorphisms for n=8,9,12",
            "nonclaim": "These are cyclic finite linking modules; no native Kahler, Floer, brane, or Hamiltonian realization is supplied."}


def lie_control():
    rows = []
    for n in (4, 6, 8):
        full, subgroup = [], []
        for permutation in permutations(range(n)):
            if all(permutation[(x+2) % n] == (permutation[x]+2) % n for x in range(n)):
                subgroup.append(permutation)
                if all(permutation[(x+1) % n] == (permutation[x]+1) % n for x in range(n)):
                    full.append(permutation)
        hostile = next(p for p in subgroup if p not in full)
        failure_x = next(x for x in range(n) if hostile[(x+1) % n] != (hostile[x]+1) % n)
        assert len(full) == n and len(subgroup) == 2*(n//2)**2
        rows.append({"n": n, "group": f"C{n}", "action": "g(x)=x+1 mod n",
                     "restricted_action": "g^2(x)=x+2 mod n",
                     "subgroup_equivariant_bijections": len(subgroup),
                     "fully_equivariant_bijections": len(full),
                     "hostile_permutation": hostile,
                     "first_failed_square": {"x": failure_x, "f_g_x": hostile[(failure_x+1) % n],
                                             "g_f_x": (hostile[failure_x]+1) % n},
                     "positive_control": list(full[0])})
    return {"control": "restriction_equivariance_does_not_produce_full_action_map",
            "cases": rows, "bound": "exhaustive bijections for regular C4,C6,C8 sets",
            "nonclaim": "No infinite building, arithmetic lattice, measurable boundary, or almost-everywhere obstruction is asserted."}


def kernel_data(matrix, modulus=81):
    kernel = [(x,y) for x in range(modulus) for y in range(modulus)
              if all(sum(matrix[i][j]*v for j,v in enumerate((x,y))) % modulus == 0 for i in range(2))]
    return {"kernel_cardinality": len(kernel),
            "kernel_killed_by_3": sum((3*x) % modulus == (3*y) % modulus == 0 for x,y in kernel),
            "kernel_killed_by_9": sum((9*x) % modulus == (9*y) % modulus == 0 for x,y in kernel),
            "cokernel_cardinality": len(kernel)}


def condensed_control():
    # Both are degree -1 -> 0 perfect complexes over Z/81, with determinant t(t+9).
    roots = []
    for t in range(81):
        diagonal = [[t, 0], [0, t+9]]
        extension = [[t, 1], [0, t+9]]
        assert det(diagonal) == det(extension) == t*(t+9)
        if det(diagonal) % 81 == 0:
            roots.append(t)
    assert roots == list(range(0,81,9))
    rows = []
    for t in (0, 1, 3, 9):
        diagonal = [[t, 0], [0, t+9]]
        extension = [[t, 1], [0, t+9]]
        a, b = kernel_data(diagonal), kernel_data(extension)
        rows.append({"t": t, "diagonal": diagonal, "extension": extension,
                     "common_integer_determinant": det(diagonal),
                     "common_determinant_mod_81": det(diagonal) % 81,
                     "diagonal_cohomology_observers": a,
                     "extension_cohomology_observers": b,
                     "cohomology_isomorphism_ruled_out": a != b})
    assert rows[0]["diagonal_cohomology_observers"]["kernel_cardinality"] == 729
    assert rows[0]["extension_cohomology_observers"]["kernel_cardinality"] == 81
    assert rows[2]["diagonal_cohomology_observers"]["kernel_killed_by_3"] == 9
    assert rows[2]["extension_cohomology_observers"]["kernel_killed_by_3"] == 3
    assert rows[1]["cohomology_isomorphism_ruled_out"] is False
    return {"control": "same_determinant_polynomial_distinct_finite_perfect_complexes",
            "ring": "Z/81", "degree": [-1,0], "root_residues": roots, "cases": rows,
            "bound": "81 scalar residues, full enumeration of 81^2 vectors at four selected residues",
            "nonclaim": "Finite perfect complexes are not identified with an actual crystalline/Nygaard, solid tensor, infinite-limit, or descent receiver."}


def main():
    started = time.perf_counter()
    config = json.loads((ROOT / CONFIG).read_text())
    assert sha256((ROOT / CONFIG).read_bytes()).hexdigest() == CONFIG_SHA
    registry = json.loads((ROOT / "benchmark-clients/manifest.json").read_text())
    halo = json.loads((ROOT / "halo-deltas/theory431/manifest.json").read_text())
    paths = ["AGENTS.md", "benchmark-halo-protocol.md", CONFIG,
             "benchmark-clients/manifest.json", "halo-deltas/theory431/manifest.json"]
    paths += [r["path"] for r in registry["clients"]]
    hash_only = [config["current_written_atlas"]["path"], config["current_written_grammar"]["path"],
                 config["data"]["atlas"], config["data"]["grammar"]]
    input_pins = [pin(path) for path in paths + hash_only]
    clients = []
    for item in registry["clients"]:
        spec = json.loads((ROOT / item["path"]).read_text())
        assert spec["automatic_promotions"] == 0 and spec["digest"] == item["digest"]
        clients.append({"client_id": spec["client_id"], "spec_version": spec["spec_version"],
                        "semantic_digest": spec["digest"],
                        "specification_campaign_state": spec["campaign_state"]["campaign"],
                        "latest_published_snapshot": halo["clients"][spec["client_id"]],
                        "hard_obligations": spec["hard_obligations"],
                        "normalized_residuals": spec["normalized_residuals"],
                        "type_guards": spec["type_guards"],
                        "forbidden_relaxations": spec["forbidden_relaxations"]})
    assert len(clients) == 4 and sum(len(c["hard_obligations"]) for c in clients) == 15
    write("baseline-view-v1.json", {"schema": "Theory432BlindBaseline-v1",
        "repository_commit": BASELINE, "input_pins": input_pins, "hash_only_paths": hash_only,
        "clients": clients, "automatic_promotions": 0,
        "source_versions": "No corpus source was read; input provenance is the published431 benchmark snapshot.",
        "exposure_boundary": "No theory432 scope/frontier, theory431 research packet, corpus, roadmap, or source was read."})
    checks = {"classical-hodge": hodge_control(), "categorical-kahler": kahler_control(),
              "discrete-lie": lie_control(), "condensed-perfectoid": condensed_control()}
    write("exact-probes-v1.json", {"schema": "Theory432BlindExactControls-v1",
        "repository_commit": BASELINE, "authority": "computationally checked finite controls; advisory only",
        "automatic_promotions": 0, "hard_discharges": [], "clients": checks,
        "freshness": "Fresh coefficient, index, action, and off-diagonal-entry changes; no historical executable was replayed."})
    print(json.dumps({"clients_checked": 4, "hard_discharges": 0, "automatic_promotions": 0,
        "exact_assertions_passed": True, "execution_seconds": time.perf_counter()-started,
        "command": "python campaign-code/theory432/blind-halo/sentinel_v1.py"}, sort_keys=True))


if __name__ == "__main__":
    main()
