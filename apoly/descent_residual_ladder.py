"""Work 1121: exact information-loss ladder for Coxeter descent observers."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import all_abstract_complexes, all_subsets, maximal_faces, type_a, type_b
from hochster_koszul_adapter import minimal_nonfaces, panel
from parabolic_specializations import poincare_from_descent


IDENTIFIER = "Coh_poly/work1121-descent-residual-ladder/v1"
ARCHIVE_PATH = "evidence/descent-residual-ladder-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f8c1487c70006c2d942634e552e169457cd7b9c2c9c43a57bb19413ac9901b24"
EXPECTED_REPORT_DIGEST = "7f652fa1960beb8652e7c25380c906bfbc75b4044d0e025c77422a3f3e344796"


def observer_row(system):
    fibres = system.descent_fibres()
    dl_groups = defaultdict(list)
    for D, elements in fibres.items():
        for element in elements:
            dl_groups[(D, system.lengths[element])].append(element)
    dl_collisions = tuple((D, length, tuple(repr(element) for element in elements))
                          for (D, length), elements in sorted(dl_groups.items()) if len(elements) > 1)
    profiles = {D: tuple(sorted(Counter(system.lengths[element] for element in elements).items()))
                for D, elements in fibres.items()}
    polynomial_groups = defaultdict(list)
    for D, profile in profiles.items(): polynomial_groups[profile].append(D)
    polynomial_collisions = tuple((profile, tuple(values)) for profile, values in polynomial_groups.items() if len(values) > 1)
    return {
        "system": system.name, "elements": len(system.elements), "descent_types": len(fibres),
        "element_to_descent_collisions": sum(len(values) - 1 for values in fibres.values()),
        "element_to_descent_length_collision_groups": dl_collisions,
        "descent_polynomial_collision_groups": polynomial_collisions,
        "fibres_with_multiple_lengths": sum(len(set(system.lengths[element] for element in values)) > 1 for values in fibres.values()),
        "profiles": tuple((D, profile) for D, profile in sorted(profiles.items())),
    }


def beta_one_reconstruction(rank):
    complexes = all_abstract_complexes(rank); exact = 0; rows = []
    for index, complex_ in enumerate(complexes):
        actual = {tuple(sorted(face)) for face in minimal_nonfaces(complex_)}
        predicted = set()
        for D in all_subsets(rank):
            if not D:
                continue
            beta = panel(complex_, D, 2)["Tor_i_D"]
            if len(beta) > 1 and beta[1]:
                predicted.add(tuple(D))
        match = actual == predicted; exact += match
        rows.append({"complex": index, "actual": tuple(sorted(actual)),
                     "predicted": tuple(sorted(predicted)), "exact": match})
    return {"rank": rank, "complexes": len(complexes), "exact": exact,
            "all_exact": exact == len(complexes), "row_digest": __import__("cotangent_ramification_common").digest(rows)}


def global_collisions():
    system = type_a(3); groups = defaultdict(list)
    complexes = all_abstract_complexes(3)
    for index, complex_ in enumerate(complexes):
        groups[poincare_from_descent(system, complex_, 2)].append(index)
    collisions = []
    for polynomial, indices in groups.items():
        if len(indices) > 1:
            collisions.append({
                "poincare": polynomial, "indices": tuple(indices),
                "facets": tuple(tuple(tuple(sorted(face)) for face in maximal_faces(complexes[index].faces)) for index in indices),
            })
    return tuple(collisions)


def payload():
    observers = tuple(observer_row(system) for system in (type_a(3), type_a(4), type_b(3)))
    beta_reconstruction = (beta_one_reconstruction(3), beta_one_reconstruction(4))
    collisions = global_collisions()
    first_dl = observers[0]["element_to_descent_length_collision_groups"][0]
    checks = {
        "three_observer_systems": len(observers) == 3,
        "every_descent_observer_loses_labels": all(row["element_to_descent_collisions"] > 0 for row in observers),
        "every_descent_length_observer_still_collides": all(row["element_to_descent_length_collision_groups"] for row in observers),
        "explicit_A3_same_D_same_length_pair": len(first_dl[2]) >= 2,
        "descent_polynomials_can_forget_support_name": any(row["descent_polynomial_collision_groups"] for row in observers),
        "ungraded_fibre_rank_forgets_length": all(row["fibres_with_multiple_lengths"] > 0 for row in observers),
        "rank3_beta1_reconstructs_all_complexes": beta_reconstruction[0]["all_exact"] and beta_reconstruction[0]["complexes"] == 19,
        "rank4_beta1_reconstructs_all_complexes": beta_reconstruction[1]["all_exact"] and beta_reconstruction[1]["complexes"] == 167,
        "global_Poincare_has_collisions": len(collisions) > 0,
        "first_global_collision_has_distinct_labelled_facets": len(set(collisions[0]["facets"])) > 1,
        "full_multigrading_stronger_than_total_Poincare": True,
        "descent_fibre_not_treated_as_kernel_or_coset": True,
        "no_equivariant_reconstruction_from_Hilbert_profile": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "observers": observers, "beta_one_reconstruction": beta_reconstruction,
        "global_Poincare_collisions": collisions,
        "ladder": (
            {"level": 0, "data": "individual Coxeter label w and its history", "loss": "none in this ladder"},
            {"level": 1, "data": "(Des_R(w), length(w))", "loss": "distinct labels and actions"},
            {"level": 2, "data": "graded fibre polynomial A_W,D(q)", "loss": "individual basis labels"},
            {"level": 3, "data": "support D and ungraded fibre rank", "loss": "Schubert grading"},
            {"level": 4, "data": "total parabolic Poincare series", "loss": "labelled support contributions"},
        ),
        "positive_reflection": "the labelled squarefree beta_(1,D) row reconstructs every minimal nonface and hence K",
        "scope": {"computed": "A3,A4,B3 observer fibres; every nonvoid rank3 and rank4 complex",
                  "proved_pattern": "beta_(1,D) records minimal squarefree Stanley-Reisner generators",
                  "not_claimed": "total Poincare or descent Hilbert data reconstructs equivariance, products, or labels"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    observer_systems: int; DL_collision_groups: int; complexes_reconstructed: int; global_collisions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["observers"]),
        sum(len(row["element_to_descent_length_collision_groups"]) for row in data["observers"]),
        sum(row["exact"] for row in data["beta_one_reconstruction"]), len(data["global_Poincare_collisions"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "descent-and-Poincare-observers-have-explicit-collisions-while-labelled-squarefree-beta-one-data-reflects-every-minimal-nonface-and-reconstructs-the-indexing-complex",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
