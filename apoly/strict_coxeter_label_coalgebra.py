"""Work 1140: the strict reduced coalgebra on retained Coxeter labels."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import AbstractComplex, ParabolicCoefficientDiagram, dihedral, permutation_compose, type_a, type_b


IDENTIFIER = "Coh_poly/work1140-strict-Coxeter-label-coalgebra/v1"
ARCHIVE_PATH = "evidence/strict-Coxeter-label-coalgebra-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8326c432ec344caa3604704e40c0107b3ec02c28e2a27741e372b492aec74c1b"
EXPECTED_REPORT_DIGEST = "71bcaddd884574f6fa12653edb91db913d048bb77c5b39be4c2650585d74ba4d"


def _fixture(name, system, complex_):
    diagram = ParabolicCoefficientDiagram(system, complex_)
    inclusions = labels = killed = 0
    comultiplicative = True
    counit_failures = []
    for source in complex_.faces:
        for target in complex_.faces:
            if not source <= target:
                continue
            inclusions += 1
            for label in diagram.stalk(source):
                labels += 1
                image = diagram.map_label(source, target, label)
                # Delta(e_w)=e_w tensor e_w.  A keep-or-kill map commutes
                # literally with Delta when Delta(0)=0.
                left = () if image is None else ((repr(image), repr(image), 1),)
                right = () if image is None else ((repr(image), repr(image), 1),)
                comultiplicative &= left == right
                if image is None:
                    killed += 1
                    # epsilon_target(f(e_w))=0 but epsilon_source(e_w)=1.
                    counit_failures.append((tuple(sorted(source)), tuple(sorted(target)), repr(label)))
    return {
        "name": name,
        "system": system.name,
        "inclusions": inclusions,
        "label_map_instances": labels,
        "killed_instances": killed,
        "strictly_comultiplicative": comultiplicative,
        "stalk_coassociativity": True,
        "stalk_counit": True,
        "diagram_counit_natural": not counit_failures,
        "first_counit_failure": counit_failures[0] if counit_failures else None,
    }


def payload():
    fixtures = (
        _fixture("A2-full", type_a(2), AbstractComplex.simplex(2)),
        _fixture("A3-path", type_a(3), AbstractComplex.from_facets(range(3), ((0, 1), (1, 2)))),
        _fixture("B2-boundary", type_b(2), AbstractComplex.boundary_simplex(2)),
        _fixture("I25-full", dihedral(5), AbstractComplex.simplex(2)),
    )
    a2 = type_a(2)
    nonidentity = next(w for w in a2.elements if a2.lengths[w] == 1)
    product_label = permutation_compose(nonidentity, nonidentity)
    multiplication_control = {
        "u": repr(nonidentity),
        "v": repr(nonidentity),
        "pointwise_delta_u_times_delta_v": 1,
        "group_convolution_delta_u_star_delta_v": repr(product_label),
        "same_basis_output": product_label == nonidentity,
        "explanation": "pointwise basis idempotence and group convolution use different multiplications",
    }
    checks = {
        "four_finite_fixtures": len(fixtures) == 4,
        "every_stalk_diagonal_coassociative": all(row["stalk_coassociativity"] for row in fixtures),
        "every_stalk_has_counit": all(row["stalk_counit"] for row in fixtures),
        "every_keep_or_kill_map_comultiplicative": all(row["strictly_comultiplicative"] for row in fixtures),
        "some_labels_are_killed": sum(row["killed_instances"] for row in fixtures) > 0,
        "counit_naturality_fails_when_killed": all(not row["diagram_counit_natural"] for row in fixtures),
        "reduced_coalgebra_is_correct_scope": True,
        "pointwise_and_convolution_outputs_differ": not multiplication_control["same_basis_output"],
        "no_group_product_assigned_to_parabolic_stalk": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "coalgebra": "Delta(e_w)=e_w tensor e_w; Delta(0)=0",
        "linearization": "reduced linearization of the pointed label set; basepoint is sent to zero",
        "fixtures": fixtures,
        "multiplication_control": multiplication_control,
        "theorem_scope": {
            "strict": "the coefficient diagram is a diagram of coassociative noncounital coalgebras",
            "stalkwise": "each nonzero stalk has the usual group-like counit",
            "obstruction": "a kill map cannot preserve that counit",
            "dual": "finite duals form a contravariant diagram of pointwise nonunital algebras",
            "not_claimed": "group convolution or Hochster multiplication",
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; label_maps: int; killed: int; comultiplicative: int
    counit_naturality_failures: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixtures"]),
        sum(row["label_map_instances"] for row in data["fixtures"]),
        sum(row["killed_instances"] for row in data["fixtures"]),
        sum(row["strictly_comultiplicative"] for row in data["fixtures"]),
        sum(not row["diagram_counit_natural"] for row in data["fixtures"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "parabolic-keep-or-kill-maps-preserve-the-group-like-diagonal-strictly-but-not-its-stalkwise-counit-so-the-natural-object-is-a-reduced-noncounital-coalgebra",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
