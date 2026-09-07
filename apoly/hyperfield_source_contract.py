"""Work 1776: machine-readable source and terminology boundary."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1776-hyperfield-source-contract/v1"
ARCHIVE_PATH = "evidence/hyperfield-source-contract-v1.json"

PINS = (
    ("krasner-residual-hypergeometry-campaign.md", "18d2372d1cb42ece7f03304516e0538e8f54e3af8b2751cb3d85ac50f93e17e5"),
    ("evidence/krasner-residual-hypergeometry-charter-v1.json", "364595b9893450e025ad888fb4a795bffb86e28929f7d8ee288f1dcabc38196e"),
    ("work-1775.md", "e0aaccba49d31a13dbc604255e839d8516f991a7cc2007294ac56b2dc782f3eb"),
)

SOURCES = (
    ("Krasner-1983", "quotient-hyperring", ("normal-multiplicative-subgroup",)),
    ("Viro-2010", "tropical-dequantization", ("named-hyperfield",)),
    ("Baker-Bowler", "matroids-over-hyperfields", ("weak-strong-separated",)),
    ("Baker-Lorscheid", "root-multiplicity", ("hyperpolynomial-caveats",)),
    ("Jun", "topological-H-points", ("scheme-and-valuation-guards",)),
    ("Lee", "valued-hyperfield-DVR-lifting", ("complete-DVR", "depth-bound")),
    ("Smith", "tropical-extension-of-tract", ("perfect-tract",)),
    ("Akian-Gaubert-Rowen", "hypersystem-envelope", ("closure-warning",)),
)

SEPARATIONS = (
    "Krasner-quotient!=two-element-Krasner-K",
    "hyperfield!=tract", "hyperfield!=hypersystem",
    "weak-matroid!=strong-matroid-in-general",
    "output-set!=witness-space", "Rel-exact!=Bing-shrinkable",
    "valued-hyperfield-tower!=perfectoid", "hyperfield-point-set!=all-topology",
)


def payload():
    text = (root() / "hyperfield-source-contract.md").read_text()
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p),
                  "exact": sha256_path(p) == e} for p, e in PINS)
    checks = {
        "three_predecessor_pins_exact": all(row["exact"] for row in pins),
        "eight_primary_source_rows": len(SOURCES) == 8,
        "eight_typed_separations": len(SEPARATIONS) == 8,
        "two_Krasner_usages_separated": "two related uses" in text,
        "colax_morphism_convention": "subseteq" in text,
        "output_and_witness_separated": "Equality of output\nsets does not identify witnesses" in text,
        "Bing_nonclaim": "called shrinkable" in text,
        "perfectoid_nonclaim": "perfectoid or condensed equivalence" in text,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "sources": tuple({"source": s, "import": i, "guards": g} for s, i, g in SOURCES),
        "typed_separations": SEPARATIONS,
        "morphism_convention": "image-of-hypersum-is-subset-of-target-hypersum",
        "authority": "source-contract-only",
        "new_theorem_claims": 0,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    sources: int; separations: int; checks: int; passed: int; failures: int
    new_theorem_claims: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["sources"]),
        len(data["typed_separations"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "hyperfield-source-and-terminology-boundary-frozen", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
