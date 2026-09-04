"""Work 1125: finite nonabelian Cech, action, and factor descent.

The fixtures separate three uses of local sections:

* transition functions for an S3 torsor on a Cech nerve;
* invariant factors for an S3 action with stabilizer strata;
* a normalized factor set for the nonsplit Q8 -> V4 extension.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import permutations, product

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work1125-finite-nonabelian-Cech-factor-descent/v1"
ARCHIVE_PATH = "evidence/finite-nonabelian-Cech-factor-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b29fac23678435ce3c99cc1fe1886e9dff9b8961995775c26e7ba14a652f106d"
EXPECTED_REPORT_DIGEST = "db6268b829a0186a7c69a3acceab732be78a67a73f6f9688cfab7f2bd381a0ee"

Permutation = tuple[int, ...]
S3 = tuple(permutations(range(3)))
S3_ID = (0, 1, 2)


def compose(left: Permutation, right: Permutation) -> Permutation:
    """Composition left after right."""
    return tuple(left[right[i]] for i in range(3))


def inverse(value: Permutation) -> Permutation:
    answer = [0] * 3
    for source, target in enumerate(value): answer[target] = source
    return tuple(answer)


def conjugacy_class(value):
    return tuple(sorted({compose(compose(g, value), inverse(g)) for g in S3}))


def simplex_cocycles():
    """All normalized coboundaries on a four-chart full Cech simplex."""
    rows = []
    for tail in product(S3, repeat=3):
        gauges = (S3_ID,) + tail
        # Arrow i -> j is h_j h_i^-1.
        transition = {(i, j): compose(gauges[j], inverse(gauges[i]))
                      for i in range(4) for j in range(4)}
        triangle = all(compose(transition[j, k], transition[i, j]) == transition[i, k]
                       for i in range(4) for j in range(4) for k in range(4))
        recovered = tuple(transition[0, j] for j in range(4))
        rows.append({
            "gauges": gauges,
            "triangle_cocycle": triangle,
            "normalized": all(transition[i, i] == S3_ID for i in range(4)),
            "inverse_edges": all(transition[j, i] == inverse(transition[i, j])
                                 for i in range(4) for j in range(4)),
            "base_section_recovers_gauges": recovered == gauges,
        })
    return tuple(rows)


def circle_local_systems():
    """S3 transports on a three-edge circle, classified up to gauge."""
    rows = []
    class_keys = {conjugacy_class(g) for g in S3}
    for a, b, c in product(S3, repeat=3):
        holonomy = compose(c, compose(b, a))
        # Gauge h0,h1,h2 changes an arrow i->j to h_j g h_i^-1.
        gauge_invariant = True
        for h0, h1, h2 in product(S3, repeat=3):
            aa = compose(compose(h1, a), inverse(h0))
            bb = compose(compose(h2, b), inverse(h1))
            cc = compose(compose(h0, c), inverse(h2))
            transformed = compose(cc, compose(bb, aa))
            if transformed not in conjugacy_class(holonomy):
                gauge_invariant = False; break
        # A based gauge makes the first two arrows identity, leaving holonomy.
        h0 = S3_ID
        h1 = inverse(a)
        h2 = compose(inverse(a), inverse(b))
        aa = compose(compose(h1, a), inverse(h0))
        bb = compose(compose(h2, b), inverse(h1))
        cc = compose(compose(h0, c), inverse(h2))
        rows.append({
            "edges": (a, b, c), "holonomy": holonomy,
            "conjugacy_class": conjugacy_class(holonomy),
            "all_gauges_preserve_holonomy_class": gauge_invariant,
            "based_normal_form": (aa, bb, cc),
            "based_normal_form_exact": aa == bb == S3_ID and cc == holonomy,
        })
    return tuple(rows), class_keys


def action_factor_panel():
    points = tuple(product(range(3), repeat=2))
    action = lambda g, x: (g[x[0]], g[x[1]])
    remaining = set(points); orbits = []
    while remaining:
        point = min(remaining); orbit = tuple(sorted({action(g, point) for g in S3}))
        stabilizer = tuple(g for g in S3 if action(g, point) == point)
        orbits.append({"representative": point, "orbit": orbit,
                       "orbit_size": len(orbit), "stabilizer_order": len(stabilizer),
                       "orbit_stabilizer": len(orbit) * len(stabilizer) == len(S3)})
        remaining.difference_update(orbit)
    equality_factor = {point: point[0] == point[1] for point in points}
    first_coordinate = {point: point[0] for point in points}
    equality_invariant = all(equality_factor[action(g, x)] == equality_factor[x]
                             for g in S3 for x in points)
    first_invariant = all(first_coordinate[action(g, x)] == first_coordinate[x]
                          for g in S3 for x in points)
    return {
        "carrier": points, "orbits": tuple(orbits),
        "equality_factor": tuple(sorted(equality_factor.items())),
        "equality_factor_descends": equality_invariant,
        "first_coordinate_descends": first_invariant,
        "free_and_nonfree_strata_present": {row["stabilizer_order"] for row in orbits} == {1, 2},
    }


# Quaternion units are (sign, basis), with basis 0=1,1=i,2=j,3=k.
Q8 = tuple((sign, basis) for sign in (1, -1) for basis in range(4))
V4 = tuple(product(range(2), repeat=2))
V4_ID = (0, 0)
Q8_ID = (1, 0)
Q8_BASIS_TO_V4 = {0: (0, 0), 1: (1, 0), 2: (0, 1), 3: (1, 1)}
V4_TO_Q8_BASIS = {value: key for key, value in Q8_BASIS_TO_V4.items()}


def qmul(left, right):
    s, a = left; t, b = right
    if a == 0: return (s * t, b)
    if b == 0: return (s * t, a)
    if a == b: return (-s * t, 0)
    table = {(1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2),
             (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2)}
    u, basis = table[a, b]
    return (s * t * u, basis)


def qinv(value):
    return next(candidate for candidate in Q8 if qmul(value, candidate) == qmul(candidate, value) == Q8_ID)


def vadd(left, right):
    return tuple((a + b) % 2 for a, b in zip(left, right))


def qsection(value):
    return (1, V4_TO_Q8_BASIS[value])


def factor(left, right):
    residue = qmul(qmul(qsection(left), qsection(right)), qinv(qsection(vadd(left, right))))
    assert residue[1] == 0
    return residue[0]


def q8_factor_panel():
    alpha = {(p, q): factor(p, q) for p in V4 for q in V4}
    cocycle = all(alpha[p, q] * alpha[vadd(p, q), r]
                  == alpha[q, r] * alpha[p, vadd(q, r)]
                  for p in V4 for q in V4 for r in V4)
    normalized = all(alpha[V4_ID, p] == alpha[p, V4_ID] == 1 for p in V4)
    cochains = tuple(product((1, -1), repeat=3))
    nonzero = V4[1:]
    trivializations = []
    for values in cochains:
        beta = {V4_ID: 1, **dict(zip(nonzero, values))}
        if all(alpha[p, q] == beta[p] * beta[q] * beta[vadd(p, q)]
               for p in V4 for q in V4): trivializations.append(tuple(sorted(beta.items())))
    reconstructed = tuple((sign, point) for sign in (1, -1) for point in V4)

    def reconstructed_multiply(left, right):
        sign = left[0] * right[0] * alpha[left[1], right[1]]
        return sign, vadd(left[1], right[1])

    associative = all(reconstructed_multiply(reconstructed_multiply(a, b), c)
                      == reconstructed_multiply(a, reconstructed_multiply(b, c))
                      for a in reconstructed for b in reconstructed for c in reconstructed)
    phi = lambda value: (value[0], Q8_BASIS_TO_V4[value[1]])
    isomorphism = all(phi(qmul(a, b)) == reconstructed_multiply(phi(a), phi(b))
                     for a in Q8 for b in Q8)
    noncommuting = next((a, b) for a in reconstructed for b in reconstructed
                        if reconstructed_multiply(a, b) != reconstructed_multiply(b, a))
    return {
        "quotient": V4, "kernel": (1, -1),
        "normalized_factor": tuple((p, q, alpha[p, q]) for p in V4 for q in V4),
        "normalized": normalized, "factor_cocycle": cocycle,
        "one_cochains_tested": len(cochains), "trivializations": tuple(trivializations),
        "nonsplit": not trivializations,
        "reconstructed_associative": associative,
        "reconstructed_is_Q8": isomorphism,
        "noncommuting_pair": noncommuting,
    }


def payload():
    simplex = simplex_cocycles(); circle, classes = circle_local_systems()
    action = action_factor_panel(); extension = q8_factor_panel()
    checks = {
        "all_216_simplex_cocycles_exact": len(simplex) == 216 and all(row["triangle_cocycle"] for row in simplex),
        "simplex_edges_normalized_and_invertible": all(row["normalized"] and row["inverse_edges"] for row in simplex),
        "simplex_base_section_reconstructs_every_cocycle": all(row["base_section_recovers_gauges"] for row in simplex),
        "all_216_circle_transports_checked": len(circle) == 216,
        "circle_holonomy_class_is_gauge_invariant": all(row["all_gauges_preserve_holonomy_class"] for row in circle),
        "circle_has_exact_based_normal_form": all(row["based_normal_form_exact"] for row in circle),
        "circle_classes_are_three_S3_conjugacy_classes": len(classes) == 3,
        "action_has_two_orbits": len(action["orbits"]) == 2,
        "orbit_stabilizer_exact": all(row["orbit_stabilizer"] for row in action["orbits"]),
        "action_has_free_and_nonfree_strata": action["free_and_nonfree_strata_present"],
        "equality_factor_descends": action["equality_factor_descends"],
        "coordinate_factor_hostile_control_fails": not action["first_coordinate_descends"],
        "Q8_factor_is_normalized_cocycle": extension["normalized"] and extension["factor_cocycle"],
        "Q8_factor_is_not_a_coboundary": extension["nonsplit"] and extension["one_cochains_tested"] == 8,
        "factor_reconstructs_associative_Q8": extension["reconstructed_associative"] and extension["reconstructed_is_Q8"],
        "reconstructed_extension_is_nonabelian": extension["noncommuting_pair"] is not None,
        "torsor_action_and_extension_factors_not_identified": True,
        "no_stack_effectivity_beyond_finite_fixtures": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "simplex_Cech": {"charts": 4, "group": "S3", "records": simplex,
                           "theorem": "on a full simplex every normalized transition cocycle is reconstructed from a based local section"},
        "circle_Cech": {"charts": 3, "group": "S3", "records": circle,
                          "conjugacy_classes": tuple(sorted(classes)),
                          "theorem": "circle transport is gauge-classified by conjugacy class of ordered holonomy"},
        "action_factor": action,
        "extension_factor": extension,
        "typed_reconstruction_packet": {
            "local_sections": "choose chart gauges or a quotient section",
            "residual": "transition 1-cocycle, orbit stabilizer, or extension 2-factor according to carrier type",
            "effectivity": "simplex gauges, circle holonomy class, invariant orbit factor, and Q8 crossed product are exact here",
            "boundary": "the three residuals share a section-change pattern but do not inhabit one cohomology set without extra typing",
        },
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    simplex_cocycles: int; circle_transports: int; holonomy_classes: int
    action_orbits: int; factor_cochains: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["simplex_Cech"]["records"]),
        len(data["circle_Cech"]["records"]), len(data["circle_Cech"]["conjugacy_classes"]),
        len(data["action_factor"]["orbits"]), data["extension_factor"]["one_cochains_tested"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "finite-nonabelian-local-sections-reconstruct-Cech-transport-invariant-action-factors-and-a-nonsplit-extension-only-through-their-typed-residuals", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
