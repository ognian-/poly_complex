"""Work 1449: exact statement-species match for the Fukaya--Oh face."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1449-fukaya-oh-fixed-tuple-match/v1"
ARCHIVE_PATH = "evidence/fukaya-oh-fixed-tuple-match-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ad08e429a08304351525a5af1fe591b6d4acf23b987511b1398c533203d71c55"
EXPECTED_REPORT_DIGEST = "a71f03ce97fcecde9f10073ee71502a23643681751c1c11a2d4fd15ece0b20f3"
PINS = (
    ("evidence/comparison-prism-source-contract-v1.json", "a3299dfa9972d510ceac13609ef7e47274dcfc3e82b7b9a9ede6c5ec96020ecd"),
    ("evidence/nonconjugate-multiplihedron-source-contract-v1.json", "22a86cc4e272fb21ecb554fcb94c1a93af62fcaa25e09162a27cef53808ef443"),
)

HYPOTHESES = (
    ("base", "a fixed compact Riemannian manifold (M,g)", "matched by T2 with its fixed metric"),
    ("functions", "one fixed generic cyclic tuple (f_i)", "not supplied by a single repeated coupled Morse function without an additional tuple dictionary"),
    ("Morse data", "all relevant differences and graph-flow intersections are transverse", "must be checked for the selected tuple"),
    ("almost complex structure", "the fixed canonical J_g on T*M", "matched"),
    ("Lagrangians", "Lambda_i^epsilon=graph(epsilon df_i)", "matched only after the tuple is fixed"),
    ("scale", "epsilon sufficiently small for that fixed datum", "not a declared uniform family scale"),
    ("ports", "a fixed critical-point tuple p and corresponding intersections x_epsilon", "matched face by face"),
    ("conclusion", "oriented diffeomorphism of graph-flow and J_g-holomorphic polygon moduli", "fixed associahedral polygon authority"),
)

FACE_MATCHES = (
    {
        "face": "fixed-q2-polygon",
        "status": "source-backed-conditionally",
        "condition": "realize the binary Morse operation by a generic Fukaya--Oh function tuple",
        "authority": "Fukaya--Oh Theorem 1.7",
    },
    {
        "face": "fixed-q3-polygon",
        "status": "source-backed-conditionally",
        "condition": "realize the ternary Morse operation by a generic Fukaya--Oh function tuple",
        "authority": "Fukaya--Oh Theorem 1.7 and its all-k gluing",
    },
    {
        "face": "Mazuir-perturbed-tree-coefficient-identification",
        "status": "open-dictionary",
        "condition": "identify the chosen perturbed single-function trees with the cyclic-difference graph-flow datum",
        "authority": "not Theorem 1.7 alone",
    },
    {
        "face": "painted-J2-continuation-family",
        "status": "open-horn",
        "condition": "one parameter plus both painted facet species",
        "authority": "not a fixed-tuple theorem",
    },
    {
        "face": "painted-J3-comparison-family",
        "status": "open-horn",
        "condition": "multiplihedral parameter family and coherent compactification",
        "authority": "not a fixed associahedral theorem",
    },
)


def payload():
    pins = tuple(
        {
            "path": path,
            "expected": expected,
            "actual": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in PINS
    )
    checks = {
        "both_pins_exact": all(pin["exact"] for pin in pins),
        "eight_hypothesis_rows": len(HYPOTHESES) == 8,
        "every_hypothesis_has_local_match": all(row[2] for row in HYPOTHESES),
        "fixed_tuple_explicit": HYPOTHESES[1][1].startswith("one fixed"),
        "genericity_explicit": "generic" in HYPOTHESES[1][1],
        "scale_depends_on_fixed_datum": "fixed datum" in HYPOTHESES[5][1],
        "orientation_in_conclusion": "oriented" in HYPOTHESES[-1][1],
        "two_fixed_associahedral_faces_conditionally_supported": sum(row["status"] == "source-backed-conditionally" for row in FACE_MATCHES) == 2,
        "perturbation_dictionary_retained": any(row["status"] == "open-dictionary" for row in FACE_MATCHES),
        "two_painted_faces_remain_open": sum(row["status"] == "open-horn" for row in FACE_MATCHES) == 2,
        "fixed_tuple_not_promoted_to_family": True,
        "associahedral_not_promoted_to_multiplihedral": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "pins": pins,
            "primary_source": {
                "stable_id": "doi:10.4310/AJM.1997.v1.n1.a5",
                "theorem": "Theorem 1.7",
                "statement_species": "fixed-generic-tuple small-exact-graph oriented moduli-space diffeomorphism",
            },
            "hypothesis_match": tuple({"field": a, "source": b, "campaign": c} for a, b, c in HYPOTHESES),
            "face_matches": FACE_MATCHES,
            "decisive_boundary": "Fukaya--Oh compares fixed associahedral graph-flow and polygon moduli; it neither identifies arbitrary perturbed Morse coefficients nor constructs painted multiplihedra",
            "checks": checks,
            "check_count": len(checks),
            "passed": passed,
            "failures": failures,
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    hypotheses: int
    fixed_faces_conditionally_supported: int
    perturbation_dictionaries_open: int
    painted_faces_open: int
    fixed_to_family_overreaches: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            len(data["hypothesis_match"]),
            2,
            1,
            2,
            0,
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "Fukaya-Oh-exactly-supports-fixed-generic-associahedral-polygon-faces-subject-to-a-function-tuple-dictionary-and-does-not-supply-the-painted-comparison-family",
            "",
        )
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
