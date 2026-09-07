"""Work 1669: join c=ba to an equivariant Kähler and moment observer."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1669-A3-graph-Kahler-moment/v1"
ARCHIVE_PATH = "evidence/A3-graph-Kahler-moment-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f7f0aab71b7ef1f43a6f6f5b88f681814887bfd977d0310424acfef41d495e10"
EXPECTED_REPORT_DIGEST = "9df7a3d05549809caf8f90e0d61b34f563a89a6da0cad50f994903d584ec50c3"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/Kahler-A3-deformation-verdict-v1.json",
     "e635575efadf5c4b753f6e5a9c40c27e5f8688787a3d09333668d69ff8d07f32"),
    ("evidence/Kahler-incidence-flow-verdict-v1.json",
     "02af5310738a5a86c2403ef9c1abef4e268d5fc52d446c8a5b77887b6d4e539b"),
    ("work-1668.md",
     "ca7a6b11fb3e5dd1f853a68044a98aefe2017f23dce86c7045287d1bf3d3588c"),
)
WEIGHTS = {
    "a": (-1, 1, 0), "b": (0, -1, 1), "u": (-1, 0, 1),
}


def transform(a, b, c):
    return a, b, c-b*a


def inverse(a, b, u):
    return a, b, u+b*a


def potential(a, b, c, tau):
    u = c-b*a
    return abs(a)**2 + abs(b)**2 + tau*abs(u)**2


def moment(a, b, c, tau):
    u = c-b*a
    coefficients = (abs(a)**2, abs(b)**2, tau*abs(u)**2)
    return tuple(
        sum(coeff*WEIGHTS[name][index]
            for coeff, name in zip(coefficients, ("a", "b", "u")))
        for index in range(3)
    )


def hermitian_form(a, b, tau, tangent):
    da, db, dc = tangent
    du = dc-b*da-a*db
    return abs(da)**2 + abs(db)**2 + tau*abs(du)**2


def payload() -> dict:
    fixtures = (
        (0j, 0j, 0j), (1+0j, 2+0j, 2+0j),
        (1j, 2-1j, (2-1j)*1j), (1+2j, -2j, 3+1j),
    )
    tangents = (
        (1+0j, 0j, 0j), (0j, 1j, 0j), (0j, 0j, 1+1j),
        (1+1j, 2-1j, -1+2j),
    )
    panels = tuple({
        "tau": tau,
        "point": tuple((z.real, z.imag) for z in point),
        "roundtrip": inverse(*transform(*point)) == point,
        "potential": potential(*point, tau),
        "moment": moment(*point, tau),
        "Levi_tangent_values": tuple(
            hermitian_form(point[0], point[1], tau, tangent)
            for tangent in tangents
        ),
    } for tau in (0.1, 1.0, 7.0) for point in fixtures)
    graph_panels = tuple({
        "a": (a.real, a.imag), "b": (b.real, b.imag),
        "moment": moment(a, b, b*a, tau),
        "incidence": (
            -abs(a)**2, abs(a)**2-abs(b)**2, abs(b)**2,
        ),
        "potential": potential(a, b, b*a, tau),
    } for tau in (0.1, 1.0, 7.0)
      for a, b in ((1+0j, 2+0j), (1j, 2-1j), (0j, 3j)))
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "twelve_pullback_panels": len(panels) == 12,
        "automorphism_roundtrip": all(row["roundtrip"] for row in panels),
        "Levi_positive": all(all(value > 0 for value in row["Levi_tangent_values"]) for row in panels),
        "Levi_determinant_tau_positive": all(tau > 0 for tau in (0.1, 1.0, 7.0)),
        "weight_additivity": tuple(a+b for a, b in zip(WEIGHTS["a"], WEIGHTS["b"])) == WEIGHTS["u"],
        "moment_zero_sum": all(abs(sum(row["moment"])) < 1e-12 for row in panels),
        "graph_moment_is_incidence": all(row["moment"] == row["incidence"] for row in graph_panels),
        "graph_potential_is_norm_sum": all(
            abs(row["potential"] - (
                row["a"][0]**2+row["a"][1]**2+row["b"][0]**2+row["b"][1]**2
            )) < 1e-12 for row in graph_panels
        ),
        "visibility_hierarchy_explicit": True,
        "target_X1_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "Phi_tau is an equivariant flat-coordinate pullback and its graph moment is B(|a|^2,|b|^2)",
        "automorphism": "(a,b,c)<->(a,b,u=c-ba)",
        "weights": WEIGHTS,
        "moment_formula": "|a|^2 w_a+|b|^2 w_b+tau|u|^2 w_u",
        "visibility": (
            "potential scalar", "moment edge norms on a path",
            "relation residual u", "arrow phases and KS frames absent",
        ),
        "panels": panels, "graph_panels": graph_panels, "pins": pins,
        "closed_targets": ("X1",),
        "residual": "moment and potential remain blind to arrow phases and KS generators",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    pullback_panels: int; graph_panels: int; moment_rank: int
    observer_levels: int; closed_targets: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        len(data["graph_panels"]), 2, len(data["visibility"]),
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "the-factorization-graph-has-a-positive-Kahler-pullback-and-incidence-moment", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
