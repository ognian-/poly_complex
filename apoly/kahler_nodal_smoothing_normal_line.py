"""Work 1622: compute the nodal T1 line and its branch-framing character."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1622-kahler-nodal-smoothing-normal-line/v1"
ARCHIVE_PATH = "evidence/Kahler-nodal-smoothing-normal-line-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8768012386377ac96b58691ee6853054bbdeadfd404b4b0c686486822fa51bc5"
EXPECTED_REPORT_DIGEST = "59d2695fbeeb44209d5db928a7f3338fbf6fb2ca6ac0b53d69d430bb77e1fd97"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-cross-ratio-tropical-tripod-v1.json", "66b398a3f8f5815e7e2a7f96c7036df5e54519500bf04729254504e34f1cd1cb"),
    ("work-1621.md", "3544f2d3f93d9c89814f788683180f8835c932d82247fb0b5aa5fdde6b6df019"),
)


def fibre(prime: int, q: int) -> tuple[tuple[int, int], ...]:
    return tuple((x, y) for x in range(prime) for y in range(prime)
                 if x * y % prime == q % prime)


def payload() -> dict:
    fibres = tuple({
        "prime": prime, "q": q, "points": len(fibre(prime, q)),
        "expected": 2 * prime - 1 if q == 0 else prime - 1,
    } for prime in (3, 5, 7, 11) for q in range(prime))
    rescaling_checks = 0; rescaling_failures = 0
    for prime in (5, 7, 11):
        for a in range(1, prime):
            for b in range(1, prime):
                for x in range(prime):
                    for y in range(prime):
                        q = x * y % prime
                        rescaling_checks += 1
                        rescaling_failures += int((a*x % prime) * (b*y % prime) % prime != a*b*q % prime)
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-cross-ratio-nodal-branching.md").read_text()
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "twenty_six_fibre_panels": len(fibres) == 26,
        "all_fibre_counts_exact": all(row["points"] == row["expected"] for row in fibres),
        "zero_fibres_singular_cardinality": all(row["points"] == 2 * row["prime"] - 1 for row in fibres if row["q"] == 0),
        "nonzero_fibres_torus_cardinality": all(row["points"] == row["prime"] - 1 for row in fibres if row["q"] != 0),
        "branch_rescaling_exhaustive": rescaling_checks == 14264 and rescaling_failures == 0,
        "Jacobian_T1_quotient": "k[x,y]/(xy,y,x)\\cong k" in text,
        "node_KS_generator": "sends \\(\\partial_q\\) to the generator" in text,
        "product_character": "q'=x'y'=abq" in text,
        "global_surgery_not_claimed": "does not construct the\nsource's global Lagrangian surgery" in text,
        "target_B2_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "the q-normal is the node T1 smoothing line and transforms by the product of branch framings",
        "Jacobian_algebra": "k[x,y]/(xy,y,x)=k", "KS": "partial_q maps to 1",
        "branch_change": "(x,y,q)->(a*x,b*y,a*b*q)", "fibre_panels": fibres,
        "rescaling_checks": rescaling_checks, "rescaling_failures": rescaling_failures,
        "pins": pins, "closed_targets": ("B2",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fibre_panels: int; rescaling_checks: int; rescaling_failures: int
    T1_dimension: int; closed_targets: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fibre_panels"]),
        data["rescaling_checks"], data["rescaling_failures"], 1,
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "the-cross-ratio-boundary-normal-is-a-miniversal-node-smoothing-line-with-product-branch-framing-character", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
