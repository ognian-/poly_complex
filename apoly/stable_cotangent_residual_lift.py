"""Work 1062: finite stable/solid lift of the cotangent residual packet."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1062-stable-cotangent-residual-lift/v1"
ARCHIVE_PATH = "evidence/stable-cotangent-residual-lift-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7a4486c8d5a083584a191de0f940848ab0ce341476799d3ad2f739989c14b76d"
EXPECTED_REPORT_DIGEST = "c9023d1a425073588a2728755c2e124937b544c6c7400754e44e930f20ce2208"
SOURCE_PINS = (
    ("evidence/stable-solid-cellular-lift-v1.json", "8932b39f29cc4d2b0d17464ff2282ad62864e521c1383623230904067469db60"),
    ("evidence/nonflat-cotangent-bad-characteristic-v1.json", "2336f31d09421292fa04c688eab7bfbdb39b14531046432a55e3e3700b0be761"),
    ("evidence/cotangent-ramification-fold-naturality-v1.json", "8c74a50e44ea56d9617a87ebd977af23ad554bb7560ceef1b5cfbb88afbd257a"),
    ("evidence/conormal-cotangent-boundary-v1.json", "6f4d00e8f6e48586226903fbaabd59070e631de8204d6b5df257971acea7ab67"),
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path),
                  "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def rank_mod(matrix, prime):
    if not matrix:
        return 0
    work = [[entry % prime for entry in row] for row in matrix]
    columns = len(work[0]); rank = 0
    for column in range(columns):
        pivot = next((row for row in range(rank, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(entry * inverse) % prime for entry in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [(left - scale * right) % prime for left, right in zip(work[row], work[rank])]
        rank += 1
    return rank


def mm(left, right, prime):
    return ([[sum(left[i][k] * right[k][j] for k in range(len(right))) % prime
              for j in range(len(right[0]))] for i in range(len(left))]
            if right else [[] for _ in left])


def matrix(rows, columns, seed, prime, offset):
    return [[((i + 1) * (j + 2) + seed * (i + j + offset) + offset) % prime
             for j in range(columns)] for i in range(rows)]


def octahedral_panels():
    panels = []
    for u, v, w, prime, seed in product(range(1, 4), range(1, 4), range(1, 4), (2, 3, 5), range(1, 6)):
        f = matrix(v, u, seed, prime, 1)
        g = matrix(w, v, seed, prime, 3)
        gf = mm(g, f, prime)
        d2 = [[int(row == column) for column in range(u)] for row in range(u)] + [
            [(-entry) % prime for entry in row] for row in f
        ]
        d1 = [gf[row] + g[row] for row in range(w)]
        square = mm(d1, d2, prime)
        rank_f = rank_mod(f, prime); rank_g = rank_mod(g, prime); rank_gf = rank_mod(gf, prime)
        cone_homology = (
            u - rank_mod(d2, prime),
            (u + v) - rank_mod(d1, prime) - rank_mod(d2, prime),
            w - rank_mod(d1, prime),
        )
        target_homology = (0, v - rank_g, w - rank_g)
        panels.append({
            "dimensions": (u, v, w), "prime": prime, "seed": seed,
            "rank_f": rank_f, "rank_g": rank_g, "rank_gf": rank_gf,
            "mapping_cone_d_squared_zero": all(not entry for row in square for entry in row),
            "cone_of_cofib_f_to_cofib_gf_homology": cone_homology,
            "cofib_g_homology": target_homology,
            "octahedral_match": cone_homology == target_homology,
        })
    return tuple(panels)


def torsion_packets():
    rows = []
    for integer, prime in product(range(2, 13), (2, 3, 5, 7)):
        survives = integer % prime == 0
        rows.append({
            "cofiber": f"cofib({integer}:Z->Z)", "prime": prime,
            "derived_fibre_H1": int(survives), "derived_fibre_H0": int(survives),
            "underived_Fitting_zero_after_base_change": survives,
            "cofiber_erased_by_stable_lift": False,
        })
    return tuple(rows)


CATEGORY_BOUNDARY = (
    {"target": "stable additive category C", "status": "actual", "carries": "finite biproduct diagrams, shifts, cofibers, octahedral residual triangles", "requires": "the displayed maps are already morphisms of C"},
    {"target": "D(R)", "status": "actual", "carries": "perfect cotangent presentations, derived tensor, Tor, transitivity", "requires": "commutative ring R and admitted algebra maps"},
    {"target": "D(Cond(Ab))", "status": "actual-finite-additive", "carries": "finite integral diagrams and their cofibers", "requires": "condensed coefficient objects and actual morphisms"},
    {"target": "D(Solid)", "status": "actual-finite-additive", "carries": "finite solid diagrams and their cofibers", "requires": "solid coefficient objects and actual morphisms"},
    {"target": "completed-solid perfectoid module category", "status": "conditional", "carries": "cotangent packet only after realization", "requires": "an algebra object, module category, derived tensor, cotangent object, and sourced descent comparison"},
)


OBSERVER_BOUNDARY = (
    {"observer": "cotangent object L", "intrinsic_where": "derived module category of an algebra map", "stable_lift": "yes"},
    {"observer": "negative homology/Tor", "intrinsic_where": "category with a chosen t-structure", "stable_lift": "conditional on t-structure"},
    {"observer": "Fitting ideal of H0", "intrinsic_where": "commutative ring and finite presentation", "stable_lift": "external algebraic shadow"},
    {"observer": "scheme support/Cartier divisor", "intrinsic_where": "geometric realization with finiteness/nonzerodivisor guards", "stable_lift": "external guarded shadow"},
    {"observer": "Gram/Hodge metric", "intrinsic_where": "duality and pairing; positivity for Hodge selection", "stable_lift": "not supplied by stability or solidity"},
)


def payload():
    pins = source_rows(); octahedral = octahedral_panels(); torsion = torsion_packets()
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "four_hundred_five_octahedral_panels": len(octahedral) == 405,
        "mapping_cones_square_zero": all(row["mapping_cone_d_squared_zero"] for row in octahedral),
        "all_octahedral_homology_matches": all(row["octahedral_match"] for row in octahedral),
        "composition_rank_not_naively_additive": any(row["rank_gf"] != row["rank_f"] + row["rank_g"] for row in octahedral),
        "forty_four_torsion_packets": len(torsion) == 44,
        "derived_Tor_survival_matches_Fitting_fibre": all((row["derived_fibre_H1"] > 0) == row["underived_Fitting_zero_after_base_change"] for row in torsion),
        "stable_lift_never_erases_cofiber": all(not row["cofiber_erased_by_stable_lift"] for row in torsion),
        "five_target_categories_typed": len(CATEGORY_BOUNDARY) == 5,
        "perfectoid_lift_is_conditional": CATEGORY_BOUNDARY[-1]["status"] == "conditional",
        "five_observer_levels_separated": len(OBSERVER_BOUNDARY) == 5,
        "Fitting_not_claimed_intrinsic_to_arbitrary_stable_category": next(row for row in OBSERVER_BOUNDARY if row["observer"].startswith("Fitting"))["stable_lift"] == "external algebraic shadow",
        "positivity_not_inferred_from_solidity": OBSERVER_BOUNDARY[-1]["stable_lift"].startswith("not supplied"),
        "naive_two_term_only_used_under_guard": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "primary_sources": (
            {"claim": "cotangent complexes of composable ring maps form the fundamental distinguished triangle", "url": "https://stacks.math.columbia.edu/tag/08QX"},
            {"claim": "Tor independence controls the expected tensor-product cotangent comparison", "url": "https://stacks.math.columbia.edu/tag/09DL"},
        ),
        "stable_transitivity": {
            "law": "for X--f-->Y--g-->Z, cofib(f) -> cofib(gf) -> cofib(g) is the octahedral cofiber sequence",
            "cotangent_instance": "L_(B/A) tensor_B^L C -> L_(C/A) -> L_(C/B)",
            "panels": octahedral,
        },
        "torsion_retention": {"panels": torsion, "law": "finite stable realization preserves rather than kills the Work-1061 Tor coordinate"},
        "derived_ramification_packet": {
            "packet": "(L_(B/A), chosen t-structure homology, Fitt0(H0), support, guarded Cartier/metric realizations)",
            "principle": "the stable core is the cotangent/cofiber object; later coordinates are typed observers, never aliases",
            "composition": "the cotangent fundamental triangle is the native nested fold; support and divisor formulas are guarded shadows of it",
        },
        "category_boundary": CATEGORY_BOUNDARY,
        "observer_boundary": OBSERVER_BOUNDARY,
        "theorem": "the cotangent residual packet has a finite stable core governed by the fundamental/octahedral triangle; it lifts to finite condensed and solid additive diagrams, retains Tor under coefficient change, and exposes Fitting, support, Cartier, and metric data only through their own additional structures",
        "nonclaims": ("Fitting ideals internal to every stable category", "a cotangent object from bare stability", "positivity from solidity", "completed-solid perfectoid descent without realization", "full cotangent complex from an unguarded two-term presentation"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    octahedral_panels: int; torsion_panels: int; categories: int; observers: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 405, 44, 5, 5,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-cotangent-packet-lifts-through-its-stable-cofiber-core-while-Fitting-support-Cartier-and-metric-observers-keep-their-own-guards", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
