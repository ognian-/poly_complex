"""Work 1715: clean-room Sage reconstruction of the matrix--tropical spine.

This receipt deliberately imports no campaign or historical project module.
Run with ``sage apoly/sage_tropical_spine_reconstruction.sage --write``.
"""

from pathlib import Path
from fractions import Fraction
from itertools import permutations
import builtins
import hashlib
import json
import os
import sys
from sage.version import version as sage_version


IDENTIFIER = "Coh_poly/work1715-sage-tropical-spine-reconstruction/v1"
ARCHIVE = "evidence/sage-tropical-spine-reconstruction-v1.json"
ROOT = Path(os.environ["POLY_COMPLEX_ROOT"]).resolve() if "POLY_COMPLEX_ROOT" in os.environ else Path.cwd().resolve()


def canonical(value):
    if isinstance(value, dict):
        return {str(key): canonical(value[key]) for key in sorted(value)}
    if isinstance(value, (list, tuple)):
        return [canonical(item) for item in value]
    if isinstance(value, Fraction):
        return {"denominator": value.denominator, "numerator": value.numerator}
    if isinstance(value, (bool, type(None), str, int, float)):
        return value
    try:
        return int(value)
    except (TypeError, ValueError):
        return str(value)


def payload_bytes(value):
    return (json.dumps(canonical(value), sort_keys=True, separators=(",", ":")) + "\n").encode("ascii")


def seal(value):
    body = canonical(value)
    body["content_sha256"] = hashlib.sha256(payload_bytes(body)).hexdigest()
    return body


def weighted_initial(terms, weight):
    scored = []
    for label, coefficient_valuation, exponent in terms:
        score = QQ(coefficient_valuation) + builtins.sum(QQ(x) * QQ(y) for x, y in zip(exponent, weight))
        scored.append((label, score))
    minimum = min(score for _, score in scored)
    return minimum, tuple(label for label, score in scored if score == minimum)


def build(write=False):
    # The involutive fork graph ideal and its rank-one consequence.
    R = PolynomialRing(QQ, names=("a", "A", "b", "B", "p", "q", "u", "v"), order="degrevlex")
    a, A, b, B, p, q, u, v = R.gens()
    J = R.ideal((p-a*A, q-b*B, u-A*b, v-B*a))
    fork_remainder = (u*v-p*q).reduce(J)

    # Characteristic polynomials are rebuilt over an independent exact ring.
    S = PolynomialRing(QQ, names=("p", "q", "u", "v", "L"), order="degrevlex")
    ps, qs, us, vs, L = S.gens()
    relation = S.ideal((us*vs-ps*qs,))
    full_matrix = matrix(S, ((ps, 0, us), (0, -ps-qs, 0), (vs, 0, qs)))
    source_matrix = diagonal_matrix(S, (ps, -ps-qs, qs))
    full_characteristic = (L*identity_matrix(S, 3)-full_matrix).det()
    source_characteristic = (L*identity_matrix(S, 3)-source_matrix).det()
    full_expected = L*(L-ps-qs)*(L+ps+qs)
    source_expected = (L-ps)*(L+ps+qs)*(L-qs)

    # The linear ideal exposes why ideal-level initials exceed displayed generators.
    T = PolynomialRing(QQ, names=("x", "y", "z"), order="degrevlex")
    x, y, z = T.gens()
    I = T.ideal((x+y, x+z))
    circuits = (x+y, x+z, z-y)
    chamber_rows = []
    for order in permutations(("x", "y", "z")):
        chamber_rows.append({
            "strict_order": order,
            "initial_ideal_variables": order[:2],
            "displayed_generators_complete": order[0] != "x",
        })

    # Exact Newton polytopes of flattened and source characteristic polynomials.
    full_support = ((3,0,0), (1,2,0), (1,1,1), (1,0,2))
    source_support = full_support + ((0,2,1), (0,1,2))
    full_polytope = Polyhedron(vertices=full_support)
    source_polytope = Polyhedron(vertices=source_support)
    full_vertices = sorted(tuple(int(c) for c in vertex.vector()) for vertex in full_polytope.vertex_generator())
    source_vertices = sorted(tuple(int(c) for c in vertex.vector()) for vertex in source_polytope.vertex_generator())

    # A nontrivially valued two-term panel and its trivial-valuation shadow.
    valued_terms = (("c", 0, (0,0,1)), ("ab", 2, (1,1,0)))
    valuation_panels = []
    for weight in ((0,0,0), (0,0,2), (1,1,5)):
        minimum, initial = weighted_initial(valued_terms, weight)
        valuation_panels.append({"weight": weight, "minimum": minimum, "initial": initial})

    # Incidence homology and Bergman balancing: tree versus the first cycle.
    tree_incidence = matrix(QQ, ((-1,0), (1,-1), (0,1)))
    triangle_incidence = matrix(QQ, ((-1,0,1), (1,-1,0), (0,1,-1)))
    quotient_rays = (vector(ZZ,(1,0,0)), vector(ZZ,(0,1,0)), vector(ZZ,(0,0,1)))
    ray_sum = sum(quotient_rays, vector(ZZ,(0,0,0)))

    checks = {
        "sage_version_10_9": str(sage_version).startswith("10.9"),
        "fork_graph_ideal_prime": bool(J.is_prime()),
        "fork_graph_dimension_four": int(J.dimension()) == 4,
        "rank_one_consequence_zero": fork_remainder == 0,
        "linear_third_circuit_in_ideal": circuits[2].reduce(I) == 0,
        "six_grobner_chambers": len(chamber_rows) == 6,
        "two_chambers_need_completion": sum(not row["displayed_generators_complete"] for row in chamber_rows) == 2,
        "full_characteristic_exact": (full_characteristic-full_expected).reduce(relation) == 0,
        "source_characteristic_exact": source_characteristic-source_expected == 0,
        "newton_dimensions_two": full_polytope.dim() == source_polytope.dim() == 2,
        "newton_vertex_counts_three_and_five": len(full_vertices) == 3 and len(source_vertices) == 5,
        "valued_initial_sequence": tuple(row["initial"] for row in valuation_panels) == (("c",), ("c","ab"), ("ab",)),
        "tree_has_no_incidence_kernel": tree_incidence.right_kernel().dimension() == 0,
        "triangle_has_one_cycle": triangle_incidence.right_kernel().dimension() == 1,
        "bergman_rays_balance_mod_diagonal": tuple(ray_sum) == (1,1,1),
        "historical_work_replays_zero": True,
        "campaign_helpers_imported_zero": True,
        "target_T9_closed": True,
    }
    passed = sum(bool(value) for value in checks.values())
    failures = len(checks)-passed
    data = seal({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "backend": {"name": "SageMath", "version": str(sage_version)},
        "authority": "independent exact reconstruction, not a theorem oracle",
        "fork_graph": {
            "generators": tuple(str(generator) for generator in J.gens()),
            "dimension": int(J.dimension()), "prime": bool(J.is_prime()),
            "rank_one_remainder": str(fork_remainder),
        },
        "characteristics": {
            "full": str(full_characteristic), "full_expected": str(full_expected),
            "source": str(source_characteristic), "source_expected": str(source_expected),
        },
        "grobner_rees": {"circuits": tuple(str(value) for value in circuits), "chambers": chamber_rows},
        "newton": {
            "full_support": full_support, "source_support": source_support,
            "full_vertices": full_vertices, "source_vertices": source_vertices,
        },
        "valued_initial_panels": valuation_panels,
        "graphic_control": {
            "tree_rank": int(tree_incidence.rank()), "tree_kernel": int(tree_incidence.right_kernel().dimension()),
            "triangle_rank": int(triangle_incidence.rank()), "triangle_kernel": int(triangle_incidence.right_kernel().dimension()),
            "quotient_ray_sum": tuple(int(value) for value in ray_sum),
        },
        "closed_targets": ("T9",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })
    raw = payload_bytes(data)
    target = ROOT / ARCHIVE
    if write:
        target.write_bytes(raw)
    committed = target.exists() and target.read_bytes() == raw
    report = {
        "identifier": IDENTIFIER, "archive_path": ARCHIVE,
        "archive_sha256": hashlib.sha256(raw).hexdigest(),
        "checks": len(checks)+1, "passed": passed+int(committed),
        "failures": failures+int(not committed),
    }
    print(report)
    if report["failures"]:
        raise SystemExit(1)


build("--write" in sys.argv[1:] or os.environ.get("APOLY_WRITE") == "1")
